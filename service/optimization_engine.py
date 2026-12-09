from model.project import Project
from model.employee import Employee
from model.allocation import Allocation

from service.recommendation_service import (
    recommend_best_employee
)

from service.workload_service import (
    get_employee_workload
)

def optimize_project(project_id):

    projects = Project.view_all()

    project = None

    for p in projects:

        if p["project_id"] == project_id:

            project = p

            break

    if project is None:

        print("Project not found")

        return

    employee, score = recommend_best_employee(project)

    if employee is None:
        print("\nNo Suitable Employee Found")

        return

    print("\nBest Employee")

    print(employee["employee_name"])

    print("Score :", score)

    allocation = {

        "employee_id": employee["employee_id"],

        "project_id": project["project_id"],

        "allocated_hours": project["required_hours"],

        "allocation_date": project["start_date"],

        "allocation_status": "Allocated"

    }

    Allocation.add(allocation)

    workload = get_employee_workload(
        employee["employee_id"]
    )

    print("\nUpdated Workload")

    print(workload)

    print("\n========== Optimization Report ==========\n")

    print("Project")

    print(project["project_name"])

    print()

    print("Assigned Employee")

    print(employee["employee_name"])

    print()

    print("Final Score")

    print(score)

    print()

    print("Hours Allocated")

    print(project["required_hours"])

    print()

    print("Status")

    print("SUCCESS")