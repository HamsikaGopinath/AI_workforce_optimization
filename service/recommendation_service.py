"""
service/recommendation_service.py
"""

from model.employee import Employee
from service.workload_service import get_employee_workload


def recommend_employee(required_hours):

    employees = Employee.view_all()

    eligible = []

    for employee in employees:

        workload = get_employee_workload(employee["employee_id"])

        if workload["available"] >= required_hours:

            eligible.append({

                "employee": employee,

                "available": workload["available"],

                "utilization": workload["utilization"]

            })

    if not eligible:
        return None

    eligible.sort(key=lambda x: x["utilization"])

    return eligible[0]

def show_recommendation():

    required_hours = int(input("Required Hours : "))

    recommendation = recommend_employee(required_hours)

    if recommendation is None:

        print("\nNo employee has sufficient available hours.")
        print("Recommendation: Hire additional employee or redistribute workload.")
        return

    employee = recommendation["employee"]

    print("\n===== BEST EMPLOYEE =====")

    print(f"Employee : {employee['employee_name']}")
    print(f"Available Hours : {recommendation['available']}")
    print(f"Utilization : {recommendation['utilization']}%")

    from database.db_connection import get_connection

    def get_employee_skill(employee_id, skill_name):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
                       SELECT skill_level
                       FROM employee_skills
                       WHERE employee_id = ?
                         AND LOWER(skill_name) = LOWER(?)
                       """, (employee_id, skill_name))

        row = cursor.fetchone()

        conn.close()

        if row:
            return row["skill_level"]

        return 0

def calculate_employee_score(employee, project):

    workload = get_employee_workload(employee["employee_id"])

    skill_level = get_employee_skill(
        employee["employee_id"],
        project["required_skill"]
    )

    if workload["available"] < project["required_hours"]:
        return None

    availability_score = (
        workload["available"] / 40
    ) * 100

    experience_score = min(
        employee["experience"] * 10,
        100
    )

    performance_score = employee["performance_score"]

    skill_score = (
        skill_level / 10
    ) * 100

    final_score = (

        skill_score * 0.40 +

        availability_score * 0.25 +

        experience_score * 0.20 +

        performance_score * 0.15

    )

    return round(final_score, 2)

def recommend_best_employee(project):

    employees = Employee.view_all()

    best_employee = None

    highest_score = -1

    for employee in employees:

        score = calculate_employee_score(
            employee,
            project
        )

        if score is None:
            continue

        if score > highest_score:

            highest_score = score

            best_employee = employee

    return best_employee, highest_score