import matplotlib.pyplot as plt
from service.analytics_service import get_employee_utilization


def employee_utilization_chart():

    employees = get_employee_utilization()

    names = []
    utilization = []

    for emp in employees:
        names.append(emp["employee_name"])
        utilization.append(emp["utilization"])

    plt.figure(figsize=(8,5))
    plt.bar(names, utilization)

    plt.title("Employee Utilization")
    plt.xlabel("Employees")
    plt.ylabel("Utilization (%)")

    plt.ylim(0, 100)

    plt.savefig("output/employee_utilization.png")

    plt.show()

from service.analytics_service import get_department_summary

def department_chart():

        departments = get_department_summary()

        labels = []
        sizes = []

        for dept in departments:
            labels.append(dept["department"])
            sizes.append(dept["employees"])

        plt.figure(figsize=(6, 6))

        plt.pie(
            sizes,
            labels=labels,
            autopct="%1.1f%%"
        )

        plt.title("Employees by Department")

        plt.savefig("output/departments.png")

        plt.show()

from model.project import Project

def project_status_chart():

        projects = Project.view_all()

        ongoing = 0
        completed = 0

        for p in projects:

            if p["status"] == "Completed":
                completed += 1
            else:
                ongoing += 1

        plt.figure(figsize=(6, 6))

        plt.pie(
            [ongoing, completed],
            labels=["Ongoing", "Completed"],
            autopct="%1.1f%%"
        )

        plt.title("Project Status")

        plt.savefig("output/project_status.png")

        plt.show()