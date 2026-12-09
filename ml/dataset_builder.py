"""
ml/dataset_builder.py

Builds a machine learning dataset automatically
from the Workforce Optimization database.
"""

import pandas as pd
from datetime import datetime

from database.db_connection import get_connection

WEEKLY_CAPACITY = 40


def calculate_skill_match(employee_skills, required_skill):
    """
    Simple baseline skill match.
    Later we'll replace this with NLP embeddings.
    """
    if not employee_skills:
        return 0

    required = required_skill.lower().strip()

    for skill in employee_skills:
        if skill.lower().strip() == required:
            return 100

    return 0


def build_dataset():

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT

        e.employee_id,
        e.employee_name,
        e.experience,

        p.project_id,
        p.project_name,
        p.required_skill,
        p.required_hours,
        p.priority,
        p.deadline,

        IFNULL(SUM(a.allocated_hours),0) AS allocated_hours

    FROM employees e

    CROSS JOIN projects p

    LEFT JOIN allocations a
        ON e.employee_id = a.employee_id

    GROUP BY
        e.employee_id,
        p.project_id
    """

    cursor.execute(query)

    rows = cursor.fetchall()

    dataset = []

    today = datetime.today()

    for row in rows:

        employee_id = row["employee_id"]
        employee_name = row["employee_name"]

        experience = row["experience"]

        project_id = row["project_id"]
        project_name = row["project_name"]

        required_skill = row["required_skill"]

        required_hours = row["required_hours"]

        priority = row["priority"]

        allocated_hours = row["allocated_hours"] or 0

        available_hours = WEEKLY_CAPACITY - allocated_hours

        utilization = round((allocated_hours / WEEKLY_CAPACITY) * 100, 2)

        # ------------------------
        # Read employee skills
        # ------------------------

        cursor.execute("""

            SELECT skill_name

            FROM employee_skills

            WHERE employee_id=?

        """, (employee_id,))

        skills = [x["skill_name"] for x in cursor.fetchall()]

        skill_match = calculate_skill_match(
            skills,
            required_skill
        )

        # ------------------------
        # Deadline Remaining
        # ------------------------

        try:

            deadline = datetime.strptime(
                row["deadline"],
                "%Y-%m-%d"
            )

            deadline_days = (deadline - today).days

        except:

            deadline_days = 0

        overtime = max(0, allocated_hours - 40)

        recommendation_score = (

            skill_match * 0.40 +

            experience * 10 * 0.25 +

            available_hours * 0.20 +

            (100 - utilization) * 0.15

        )

        dataset.append({

            "employee_id": employee_id,

            "employee_name": employee_name,

            "project_id": project_id,

            "project_name": project_name,

            "skill_match": skill_match,

            "experience": experience,

            "allocated_hours": allocated_hours,

            "available_hours": available_hours,

            "utilization": utilization,

            "required_hours": required_hours,

            "project_priority": priority,

            "deadline_days": deadline_days,

            "overtime": overtime,

            "recommendation_score":
                round(recommendation_score, 2)

        })

    conn.close()

    df = pd.DataFrame(dataset)

    df.to_csv(
        "output/dataset.csv",
        index=False
    )

    print()

    print("Dataset Created Successfully")

    print(df.head())

    return df


if __name__ == "__main__":

    build_dataset()