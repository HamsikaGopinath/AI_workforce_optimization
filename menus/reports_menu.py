"""
menus/reports_menu.py
"""
"""
from reports.employee_report import generate_employee_report
from reports.project_report import generate_project_report
from reports.utilization_report import generate_utilization_report
from reports.csv_report import (
    export_employee_csv,
    export_project_csv,
    export_utilization_csv
)
from reports.ai_optimization_report import AIOptimizationReport


def reports_menu():

    while True:

        print("\n" + "=" * 50)
        print("               REPORTS MENU")
        print("=" * 50)

        print("1. Employee Report")
        print("2. Project Report")
        print("3. Utilization Report")
        print("4. AI Optimization Report")
        print("-" * 50)
        print("5. Export Employee CSV")
        print("6. Export Project CSV")
        print("7. Export Utilization CSV")
        print("8. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":

            generate_employee_report()

        elif choice == "2":

            generate_project_report()

        elif choice == "3":

            generate_utilization_report()

        elif choice == "4":

            AIOptimizationReport().generate()

        elif choice == "5":

            export_employee_csv()

        elif choice == "6":

            export_project_csv()

        elif choice == "7":

            export_utilization_csv()

        elif choice == "8":

            break

        else:

            print("\nInvalid Choice! Please try again.")
            
            """

"""
menus/report_menu.py
"""

from service.report_service import view_all_reports, generate_summary_report


def report_menu():

    while True:

        print("\n====== Reports Management ======")
        print("1. View Executive Summary Report")
        print("2. View All Visual PNG Report Logs")
        print("3. Back")

        choice = input("\nEnter Choice : ").strip()

        if choice == "1":
            generate_summary_report()

        elif choice == "2":
            view_all_reports()

        elif choice == "3":
            break

        else:
            print("\nInvalid choice! Please try again.")