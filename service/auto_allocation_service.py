"""
=========================================================
Automatic AI Allocation Service
=========================================================

Automatically allocates the best employee
to a project using the trained ML model.

Author : AI Workforce Optimization
"""

import sqlite3

from ml.predictor import recommend_best_employee
from database.db_connection import get_connection


class AutoAllocationService:

    def __init__(self):

        self.connection = get_connection()

        self.cursor = self.connection.cursor()

    # ------------------------------------------------------

    def allocate(self):

        print("\n======================================")
        print(" Automatic AI Allocation")
        print("======================================")

        try:

            project_id = int(input("\nEnter Project ID : "))

            employee = recommend_best_employee(project_id)

            if employee is None:

                print("\nNo employee recommended.")

                return

            employee_id = int(employee["employee_id"])

            allocated_hours = float(employee["required_hours"])

            self.cursor.execute("""

                INSERT INTO allocations
                (
                    employee_id,
                    project_id,
                    allocated_hours
                )

                VALUES
                (
                    ?,
                    ?,
                    ?
                )

            """,

            (

                employee_id,

                project_id,

                allocated_hours

            ))

            self.connection.commit()

            print("\nEmployee Allocated Successfully")

            print(f"Employee : {employee_id}")

            print(f"Project  : {project_id}")

        except sqlite3.Error as e:

            print(e)

    # ------------------------------------------------------

    def close(self):

        self.connection.close()


if __name__ == "__main__":

    service = AutoAllocationService()

    service.allocate()

    service.close()