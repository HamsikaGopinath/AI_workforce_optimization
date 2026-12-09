"""
service/report_service.py
"""

import os
from model.report import Report
from model.allocation import Allocation
from model.timesheet import Timesheet


def view_all_reports():
    print("\n========== GENERATED REPORTS & ARTIFACTS ==========\n")
    reports = Report.view_all()

    if not reports:
        print("No reports found in system.")
        return

    for rep in reports:
        rep_dict = dict(rep)
        path = rep_dict.get("report_path", "")
        exists_status = " [File Exists]" if os.path.exists(path) else " [File Missing]"

        print(f"ID: {rep_dict.get('report_id')} | "
              f"Type: {rep_dict.get('report_type')} | "
              f"Name: {rep_dict.get('report_name')} | "
              f"Path: {path}{exists_status}")


def generate_summary_report():
    print("\n========== EXECUTIVE SUMMARY REPORT ==========\n")

    allocations = Allocation.view_all() or []
    timesheets = Timesheet.view_all() or []

    total_allocations = len(allocations)
    total_logged_hours = sum([dict(t).get("total_hours", 0) for t in timesheets])
    total_ot_hours = sum([dict(t).get("overtime_hours", 0) for t in timesheets])

    print(f" • Total Resource Allocations : {total_allocations}")
    print(f" • Total Timesheet Log Entries : {len(timesheets)}")
    print(f" • Total Logged Work Hours     : {total_logged_hours:.2f} hrs")
    print(f" • Total Overtime Hours Logged : {total_ot_hours:.2f} hrs")
    print("=" * 45)