"""
database/initialize_db.py

Creates all database tables for the
AI Workforce Optimization Platform.
"""

from database.db_connection import get_connection
import database.sql as sql


def initialize_database():
    """
    Creates all required tables.
    """

    connection = get_connection()

    cursor = connection.cursor()

    # Enable Foreign Keys
    cursor.execute("PRAGMA foreign_keys = ON;")

    tables = [

        ("Departments", sql.CREATE_DEPARTMENT_TABLE),

        ("Managers", sql.CREATE_MANAGER_TABLE),

        ("Employees", sql.CREATE_EMPLOYEE_TABLE),

        ("Employee Skills", sql.CREATE_SKILL_TABLE),

        ("Projects", sql.CREATE_PROJECT_TABLE),

        ("Project Skills", sql.CREATE_PROJECT_SKILL_TABLE),
        
        ("Allocations", sql.CREATE_ALLOCATION_TABLE),

        ("Timesheets", sql.CREATE_TIMESHEETS_TABLE),

        ("Attendance", sql.CREATE_ATTENDANCE_TABLE),

        ("Recommendations", sql.CREATE_RECOMMENDATION_TABLE),

        ("Reports", sql.CREATE_REPORT_TABLE)

    ]

    print("\nCreating Database Tables...\n")

    for table_name, query in tables:

        cursor.execute(query)

        print(f"✓ {table_name} table created")

    connection.commit()

    print("\nDatabase initialized successfully!")

    connection.close()


if __name__ == "__main__":
    initialize_database()