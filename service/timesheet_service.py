"""
service/timesheet_service.py
"""

import os
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

from model.allocation import Allocation
from model.employee import Employee
from model.project import Project
from model.timesheet import Timesheet
from model.report import Report


def generate_timesheet_chart(project_name, emp_name, dates, total_hours, output_path):
    """
    Renders a visual PNG chart of the employee's weekly workload allocation.
    """
    plt.figure(figsize=(9, 4.5))
    bars = plt.bar(dates, total_hours, color='#1f77b4', edgecolor='black', alpha=0.85)

    plt.axhline(y=8, color='r', linestyle='--', label='Standard Capacity (8h/day)')

    # Annotate bar heights
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2., height + 0.1,
                 f'{height:.1f}h', ha='center', va='bottom', fontsize=9)

    plt.title(f"AI Automated Timesheet Workload\nEmployee: {emp_name} | Project: {project_name}", fontsize=12,
              fontweight='bold')
    plt.xlabel("Work Date", fontsize=10)
    plt.ylabel("Hours Worked", fontsize=10)
    plt.ylim(0, max(max(total_hours, default=8) + 3, 12))
    plt.legend(loc="upper right")
    plt.grid(axis='y', linestyle=':', alpha=0.6)
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=200)
    plt.close()


def generate_auto_timesheets(project_id):
    """
    Called automatically after allocation to generate timesheet logs and visual PNG charts.
    """
    print(f"\n==================================================")
    print(f"   AI AUTOMATED TIMESHEET & PNG GENERATOR")
    print(f"==================================================\n")

    # Fetch project details safely
    project = Project.search(project_id)
    if not project:
        print(f"Error: Project ID {project_id} not found.")
        return

    proj_dict = dict(project) if hasattr(project, "keys") or isinstance(project, dict) else {}
    project_name = proj_dict.get("project_name", f"Project #{project_id}")
    deadline = proj_dict.get("deadline", "N/A")
    proj_status = proj_dict.get("status", "Ongoing")

    # Fetch all allocations for this project safely
    raw_allocations = Allocation.get_by_project(project_id) if hasattr(Allocation, "get_by_project") else []

    if not raw_allocations:
        print(f"No allocations found for Project ID {project_id}.")
        return

    # Normalize allocations list
    if isinstance(raw_allocations, dict) or hasattr(raw_allocations, "keys"):
        allocations = [raw_allocations]
    elif isinstance(raw_allocations, list):
        allocations = raw_allocations
    else:
        allocations = [raw_allocations]

    today = datetime.now()
    work_days = [(today + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(5)]  # Mon-Fri schedule

    for alloc in allocations:
        # Safeguard conversion against integers, tuples, and sqlite3.Row objects
        if isinstance(alloc, dict):
            alloc_dict = alloc
        elif hasattr(alloc, "keys"):
            alloc_dict = dict(alloc)
        elif isinstance(alloc, (int, str)):
            fetched = Allocation.search(int(alloc)) if hasattr(Allocation, 'search') else None
            alloc_dict = dict(fetched) if fetched and hasattr(fetched, "keys") else {}
        elif isinstance(alloc, (tuple, list)) and len(alloc) >= 3:
            alloc_dict = {
                "allocation_id": alloc[0],
                "project_id": alloc[1],
                "employee_id": alloc[2],
                "allocated_hours": alloc[3] if len(alloc) > 3 else 40
            }
        else:
            alloc_dict = {}

        emp_id = alloc_dict.get("employee_id")
        if not emp_id:
            continue

        emp = Employee.search(emp_id)
        if not emp:
            continue

        emp_dict = dict(emp) if hasattr(emp, "keys") or isinstance(emp, dict) else {}
        emp_name = emp_dict.get("employee_name", f"Employee #{emp_id}")

        allocated_weekly_hours = alloc_dict.get("allocated_hours", 40)

        try:
            allocated_weekly_hours = float(allocated_weekly_hours)
        except (ValueError, TypeError):
            allocated_weekly_hours = 40.0

        daily_reg_hours = min(round(allocated_weekly_hours / 5.0, 2), 8.0)
        daily_ot_hours = round(max(0.0, (allocated_weekly_hours / 5.0) - 8.0), 2)

        daily_total = daily_reg_hours + daily_ot_hours
        workload_pct = round((daily_total / 8.0) * 100, 2)

        chart_dates = []
        chart_hours = []

        # 1. Insert daily entries into timesheets table
        for date_str in work_days:
            timesheet_entry = {
                "employee_id": emp_id,
                "project_id": project_id,
                "work_date": date_str,
                "task": f"AI Allocated Task execution for {project_name}",
                "regular_hours": daily_reg_hours,
                "overtime_hours": daily_ot_hours,
                "total_hours": daily_total,
                "workload_percentage": workload_pct,
                "project_deadline": deadline,
                "project_status": proj_status,
                "generated_by": "AI System"
            }
            Timesheet.add(timesheet_entry)

            chart_dates.append(date_str[5:])  # MM-DD
            chart_hours.append(daily_total)

        # 2. Generate Matplotlib Chart (PNG)
        png_filename = f"reports/png/timesheet_p{project_id}_e{emp_id}_{int(today.timestamp())}.png"
        generate_timesheet_chart(project_name, emp_name, chart_dates, chart_hours, png_filename)

        # 3. Save reference into reports table
        report_data = {
            "report_name": f"Timesheet Visual - {emp_name} ({project_name})",
            #"report_type": "Timesheet_PNG",
            "project_id": project_id,
            "report_path": png_filename
        }
        Report.add(report_data)

        print(f" ✓ Generated Timesheets & Visual Chart for '{emp_name}' -> {png_filename}")

    print("\nAI Timesheet schedule & report generation completed successfully!")


def view_all_timesheets():
    """
    Displays all timesheet entries in tabular list.
    """
    print("\n========== AI TIMESHEETS ==========\n")
    timesheets = Timesheet.view_all()

    if not timesheets:
        print("No timesheet logs found.")
        return

    for t in timesheets:
        t_dict = dict(t) if hasattr(t, "keys") or isinstance(t, dict) else t
        print(t_dict)