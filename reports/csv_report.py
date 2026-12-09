import csv
import os

from model.employee import Employee
from model.project import Project
from service.analytics_service import get_employee_utilization


OUTPUT_FOLDER = "output"


def ensure_output_folder():
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def export_employee_csv():

    ensure_output_folder()

    employees = Employee.view_all()

    filename = os.path.join(
        OUTPUT_FOLDER,
        "employees.csv"
    )

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Employee ID",
            "Name",
            "Designation",
            "Department ID",
            "Manager ID",
            "Experience",
            "Performance",
            "Salary"
        ])

        for emp in employees:

            writer.writerow([
                emp["employee_id"],
                emp["employee_name"],
                emp["designation"],
                emp["department_id"],
                emp["manager_id"],
                emp["experience"],
                emp["performance_score"],
                emp["salary"]
            ])

    print(f"\nEmployee report exported successfully.\nFile: {filename}")


def export_project_csv():

    ensure_output_folder()

    projects = Project.view_all()

    filename = os.path.join(
        OUTPUT_FOLDER,
        "projects.csv"
    )

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Project ID",
            "Project Name",
            "Client",
            "Required Hours",
            "Priority",
            "Status"
        ])

        for project in projects:

            writer.writerow([
                project["project_id"],
                project["project_name"],
                project["client_name"],
                project["required_hours"],
                project["priority"],
                project["status"]
            ])

    print(f"\nProject report exported successfully.\nFile: {filename}")


def export_utilization_csv():

    ensure_output_folder()

    employees = get_employee_utilization()

    filename = os.path.join(
        OUTPUT_FOLDER,
        "utilization.csv"
    )

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Employee",
            "Allocated Hours",
            "Available Hours",
            "Utilization (%)"
        ])

        for emp in employees:

            writer.writerow([
                emp["employee_name"],
                emp["allocated"],
                emp["available"],
                emp["utilization"]
            ])

    print(f"\nUtilization report exported successfully.\nFile: {filename}")