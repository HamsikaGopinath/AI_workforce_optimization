"""
=========================================================
AI Dashboard Service
=========================================================

Displays live statistics from the Workforce Optimization
Platform.

Author : AI Workforce Optimization System
"""

import pandas as pd
from optimization.workload_balancer import WorkloadBalancer
from optimization.hiring_recommender import HiringRecommender
from optimization.deadline_predictor import DeadlinePredictor

"""
class DashboardService:

    def __init__(self):

        self.df = pd.read_csv("output/processed_dataset.csv")

    # --------------------------------------------------

    def basic_statistics(self):

        print("\n" + "=" * 60)
        print("             WORKFORCE DASHBOARD")
        print("=" * 60)

        print(f"Employees           : {self.df['employee_id'].nunique()}")
        print(f"Projects            : {self.df['project_id'].nunique()}")
        print(f"Average Utilization : {self.df['utilization'].mean()*100:.2f}%")
        print(f"Average Experience  : {self.df['experience'].mean():.2f}")

    # --------------------------------------------------

    def workload_summary(self):

        overloaded = len(self.df[self.df["utilization"] >= 0.85])

        underloaded = len(self.df[self.df["utilization"] < 0.60])

        print("\n------------- Workload -------------")

        print(f"Overloaded Employees : {overloaded}")
        print(f"Available Employees  : {underloaded}")

    # --------------------------------------------------

    def deadline_summary(self):

        predictor = DeadlinePredictor()

        result = predictor.predict()

        high = len(result[result["Risk Level"] == "HIGH"])
        medium = len(result[result["Risk Level"] == "MEDIUM"])
        low = len(result[result["Risk Level"] == "LOW"])

        print("\n----------- Deadline Risk ----------")

        print(f"High Risk Projects   : {high}")
        print(f"Medium Risk Projects : {medium}")
        print(f"Low Risk Projects    : {low}")

    # --------------------------------------------------

    def hiring_summary(self):

        hiring = HiringRecommender()

        score = hiring.hiring_needed()

        print("\n---------- Hiring Analysis ---------")

        print(f"Hiring Score : {score}/100")

        if score >= 70:

            print("Recommendation : Immediate Hiring")

        elif score >= 40:

            print("Recommendation : Moderate Hiring")

        else:

            print("Recommendation : Current Staff Sufficient")

    # --------------------------------------------------

    def optimization_summary(self):

        balancer = WorkloadBalancer()

        overloaded = balancer.find_overloaded()

        available = balancer.find_available()

        print("\n------ AI Optimization Summary -----")

        print(f"Employees to Rebalance : {len(overloaded)}")
        print(f"Available Resources    : {len(available)}")

    # --------------------------------------------------

    def display_dashboard(self):

        self.basic_statistics()

        self.workload_summary()

        self.deadline_summary()

        self.hiring_summary()

        self.optimization_summary()

        print("\n" + "=" * 60)
        print("Dashboard Generated Successfully")
        print("=" * 60)


if __name__ == "__main__":

    dashboard = DashboardService()

    dashboard.display_dashboard()
    
    
    """

"""
service/dashboard_service.py
"""

from model.employee import Employee
from model.project import Project
from model.allocation import Allocation
from model.timesheet import Timesheet


def show_dashboard():
    print("\n" + "=" * 60)
    print("          AI WORKFORCE OPTIMIZATION DASHBOARD          ")
    print("=" * 60)

    # 1. High-Level Metrics
    employees = Employee.view_all() or []
    projects = Project.view_all() or []
    allocations = Allocation.view_all() or []
    timesheets = Timesheet.view_all() or []

    active_emp_count = sum(1 for e in employees if dict(e).get("status") == "Active")
    ongoing_proj_count = sum(1 for p in projects if dict(p).get("status") == "Ongoing")

    print(f"\n📊 SYSTEM OVERVIEW")
    print(f" ├─ Total Active Employees  : {active_emp_count} / {len(employees)}")
    print(f" ├─ Ongoing Projects        : {ongoing_proj_count} / {len(projects)}")
    print(f" ├─ Total Active Allocations: {len(allocations)}")
    print(f" └─ Total Timesheet Entries : {len(timesheets)}")

    # 2. Capacity & Workload Utilization
    print(f"\n⚡ WORKLOAD & CAPACITY UTILIZATION")
    total_capacity = sum([dict(e).get("max_hours_per_week", 40) or 40 for e in employees if dict(e).get("status") == "Active"])
    total_allocated = sum([dict(e).get("current_allocated_hours", 0) or 0 for e in employees if dict(e).get("status") == "Active"])

    utilization_rate = (total_allocated / total_capacity * 100) if total_capacity > 0 else 0.0

    print(f" ├─ Organization Capacity  : {total_capacity} hrs/week")
    print(f" ├─ Currently Allocated     : {total_allocated} hrs/week")
    print(f" └─ Workforce Utilization   : {utilization_rate:.1f}%")

    # 3. Employee Allocation Status Breakdown
    print(f"\n👥 EMPLOYEE WORKLOAD BREAKDOWN")
    for emp in employees:
        e_dict = dict(emp)
        e_name = e_dict.get("employee_name", "N/A")
        e_curr = e_dict.get("current_allocated_hours", 0) or 0
        e_max = e_dict.get("max_hours_per_week", 40) or 40

        pct = (e_curr / e_max) * 100 if e_max > 0 else 0.0
        status_flag = "⚠️ OVERLOADED" if pct > 100 else ("✅ BALANCED" if pct > 0 else "💤 IDLE")

        print(f" ├─ {e_name:<20} : {e_curr:>2}/{e_max} hrs ({pct:>5.1f}%) [{status_flag}]")

    print("\n" + "=" * 60 + "\n")