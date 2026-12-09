"""
service/auto_allocation_workflow.py
-----------------------------------
End-to-End Automatic Allocation Pipeline:
1. Add Project
2. AI Reads Skills & Finds Best Candidates
3. Checks Daily/Weekly/Monthly Workloads
4. Distributes Work & Stores Allocation
5. Generates PNG Timesheet
6. Updates Dashboard
7. Rebuilds and Updates ML Dataset
"""

import os
from datetime import datetime, timedelta
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

from database.db_connection import get_connection
from crud.create import insert_record
from constants import PROJECT_TABLE, ALLOCATION_TABLE, TIMESHEET_TABLE
from ml.dataset_builder import build_dataset
from ml.feature_engineering import engineer_features
from optimization.optimizer import WorkforceOptimizer
from service.dashboard_service import DashboardService
import config


class AutoAllocationPipeline:
    def __init__(self):
        self.conn = get_connection()

    # -------------------------------------------------------------
    # STEP 1 & 2: Read Project & Find Best Candidate using AI
    # -------------------------------------------------------------
    def find_best_employee(self, project_id):
        # Trigger ML feature engineering to update dataset features
        engineer_features()
        optimizer = WorkforceOptimizer()
        optimizer.predict_confidence()
        optimizer.calculate_score()

        best_candidate = optimizer.optimize_project(project_id)
        return best_candidate

    # -------------------------------------------------------------
    # STEP 3 & 4: Check Workload, Distribute Work, and Store Allocation
    # -------------------------------------------------------------
    def allocate_and_distribute(self, project_id, employee_id, required_hours, start_date, deadline):
        cursor = self.conn.cursor()

        # Check existing weekly/monthly workload for employee
        cursor.execute("""
                       SELECT COALESCE(SUM(allocated_hours), 0)
                       FROM allocations
                       WHERE employee_id = ?
                       """, (employee_id,))
        current_allocated = cursor.fetchone()[0]

        remaining_capacity = config.MAX_WEEKLY_HOURS - current_allocated
        print(f"\n[INFO] Employee {employee_id} Current Capacity: {current_allocated}/{config.MAX_WEEKLY_HOURS} hrs.")

        # Store Allocation Record
        allocation_data = {
            "employee_id": int(employee_id),
            "project_id": int(project_id),
            "allocated_hours": int(required_hours),
            "allocation_start": start_date,
            "allocation_end": deadline,
            "allocation_status": "Allocated"
        }
        allocation_id = insert_record(ALLOCATION_TABLE, allocation_data)

        # Distribute daily hours across duration
        s_date = datetime.strptime(start_date, "%Y-%m-%d")
        e_date = datetime.strptime(deadline, "%Y-%m-%d")
        days = (e_date - s_date).days + 1
        days = max(1, days)

        daily_hours = round(required_hours / days, 2)
        curr_date = s_date

        while curr_date <= e_date:
            reg_hours = min(daily_hours, config.MAX_DAILY_HOURS)
            ovt_hours = max(0.0, daily_hours - config.MAX_DAILY_HOURS)

            timesheet_entry = {
                "employee_id": int(employee_id),
                "project_id": int(project_id),
                "work_date": curr_date.strftime("%Y-%m-%d"),
                "task": f"Project Allocation ID {allocation_id}",
                "regular_hours": reg_hours,
                "overtime_hours": ovt_hours,
                "total_hours": daily_hours,
                "workload_percentage": round((daily_hours / config.MAX_DAILY_HOURS) * 100, 2),
                "project_deadline": deadline,
                "project_status": "Ongoing",
                "generated_by": "AI Pipeline"
            }
            insert_record(TIMESHEET_TABLE, timesheet_entry)
            curr_date += timedelta(days=1)

        print(f"[SUCCESS] Work allocated & Daily Timesheets recorded for Employee {employee_id}.")
        return allocation_id

    # -------------------------------------------------------------
    # STEP 5: Generate PNG Timesheet
    # -------------------------------------------------------------
    def generate_png_timesheet(self, employee_id, project_id):
        cursor = self.conn.cursor()
        cursor.execute("""
                       SELECT e.employee_name,
                              p.project_name,
                              t.work_date,
                              t.regular_hours,
                              t.overtime_hours,
                              t.total_hours
                       FROM timesheets t
                                JOIN employees e ON t.employee_id = e.employee_id
                                JOIN projects p ON t.project_id = p.project_id
                       WHERE t.employee_id = ?
                         AND t.project_id = ?
                       ORDER BY t.work_date ASC
                       """, (employee_id, project_id))
        records = cursor.fetchall()

        if not records:
            return

        emp_name = records[0]["employee_name"]
        proj_name = records[0]["project_name"]

        # Create Image Canvas
        img_w, img_h = 800, 200 + (len(records) * 35)
        image = Image.new("RGB", (img_w, img_h), color=(255, 255, 255))
        draw = ImageDraw.Draw(image)

        # Draw Headers
        draw.text((30, 30), f"AI GENERATED TIMESHEET", fill=(0, 51, 102))
        draw.text((30, 60), f"Employee: {emp_name} | Project: {proj_name}", fill=(0, 0, 0))
        draw.line([(30, 90), (770, 90)], fill=(0, 0, 0), width=2)

        # Table Header
        draw.text((30, 100), "Date", fill=(0, 0, 0))
        draw.text((200, 100), "Regular Hrs", fill=(0, 0, 0))
        draw.text((400, 100), "Overtime Hrs", fill=(0, 0, 0))
        draw.text((600, 100), "Total Hrs", fill=(0, 0, 0))
        draw.line([(30, 125), (770, 125)], fill=(180, 180, 180), width=1)

        # Rows
        y = 135
        for row in records:
            draw.text((30, y), str(row["work_date"]), fill=(50, 50, 50))
            draw.text((200, y), str(row["regular_hours"]), fill=(50, 50, 50))
            draw.text((400, y), str(row["overtime_hours"]), fill=(50, 50, 50))
            draw.text((600, y), str(row["total_hours"]), fill=(50, 50, 50))
            y += 30

        output_path = os.path.join(config.TIMESHEET_FOLDER, f"timesheet_emp_{employee_id}_proj_{project_id}.png")
        image.save(output_path)
        print(f"[SUCCESS] Generated PNG Timesheet saved at: {output_path}")

    # -------------------------------------------------------------
    # STEP 6 & 7: Update Dashboard and ML Dataset
    # -------------------------------------------------------------
    def complete_pipeline(self, project_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM projects WHERE project_id = ?", (project_id,))
        proj = cursor.fetchone()

        if not proj:
            print("[ERROR] Project not found.")
            return

        print(f"\n---> STARTING PIPELINE FOR PROJECT: {proj['project_name']} <---")

        # Step 2: AI best match
        best_employee = self.find_best_employee(project_id)
        emp_id = int(best_employee["employee_id"])

        # Step 3 & 4: Work distribution & DB Allocation
        self.allocate_and_distribute(
            project_id=project_id,
            employee_id=emp_id,
            required_hours=proj["required_hours"],
            start_date=proj["start_date"],
            deadline=proj["deadline"]
        )

        # Step 5: Save PNG Timesheet
        self.generate_png_timesheet(emp_id, project_id)

        # Step 6: Trigger Dataset rebuild to update ML records
        print("\n[INFO] Updating ML Dataset...")
        build_dataset()
        engineer_features()

        # Step 7: Update Dashboard Summary
        print("\n[INFO] Updating AI Dashboard Metrics...")
        dashboard = DashboardService()
        dashboard.display_dashboard()

        print(f"\n---> AUTOMATIC ALLOCATION PIPELINE COMPLETED SUCCESSFULLY <---")


# =============================================================
# Execution Handler
# =============================================================
def run_automatic_pipeline():
    # Example: Step 1 - Add a New Project
    print("\n========== ADD NEW PROJECT & AUTO-ALLOCATE ==========")
    project_data = {
        "project_name": input("Project Name: "),
        "client_name": input("Client Name: "),
        "required_skill": input("Required Skill: "),
        "required_skill_level": int(input("Required Skill Level (1-10): ")),
        "required_experience": int(input("Required Experience (Years): ")),
        "required_hours": int(input("Required Hours: ")),
        "team_size": 1,
        "budget": float(input("Budget: ")),
        "manager_id": int(input("Manager ID: ")),
        "start_date": input("Start Date (YYYY-MM-DD): "),
        "deadline": input("Deadline (YYYY-MM-DD): "),
        "priority": input("Priority (High/Medium/Low): ")
    }

    # Add Project into Database
    project_id = insert_record(PROJECT_TABLE, project_data)
    print(f"\n[SUCCESS] Project Created with ID: {project_id}")

    # Run the full pipeline automatically
    pipeline = AutoAllocationPipeline()
    pipeline.complete_pipeline(project_id)


if __name__ == "__main__":
    run_automatic_pipeline()