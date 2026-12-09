"""
service/analytics_service.py
"""

from model.employee import Employee
from service.workload_service import get_employee_workload


def get_employee_utilization():

    employees = Employee.view_all()

    result = []

    for employee in employees:

        workload = get_employee_workload(employee["employee_id"])

        result.append({

            "employee_id": employee["employee_id"],

            "employee_name": employee["employee_name"],

            "capacity": workload["capacity"],

            "allocated": workload["allocated"],

            "available": workload["available"],

            "utilization": workload["utilization"]

        })

    return result

def get_overloaded_employees():

    overloaded = []

    for employee in get_employee_utilization():

        if employee["utilization"] > 100:

            overloaded.append(employee)

    return overloaded

def get_high_utilization(threshold=80):

    result = []

    for employee in get_employee_utilization():

        if employee["utilization"] >= threshold:

            result.append(employee)

    return result

def get_underutilized(threshold=50):

    result = []

    for employee in get_employee_utilization():

        if employee["utilization"] < threshold:

            result.append(employee)

    return result

def get_bench_employees():

    result = []

    for employee in get_employee_utilization():

        if employee["allocated"] == 0:

            result.append(employee)

    return result

from model.department import Department


def get_department_summary():

    departments = Department.view_all()

    summary = []

    employees = Employee.view_all()

    for department in departments:

        count = 0

        for employee in employees:

            if employee["department_id"] == department["department_id"]:

                count += 1

        summary.append({

            "department": department["department_name"],

            "employees": count

        })

    return summary