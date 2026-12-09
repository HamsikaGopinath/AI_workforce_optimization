"""
analytics/sql_analytics.py

Database Analytics using SQL Aggregate Functions

This module performs database-level analysis which will later
be used by the AI Prediction and Optimization modules.
"""

from database.db_connection import get_connection


# =====================================================
# EMPLOYEE STATISTICS
# =====================================================

def employee_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS total_employees,
            ROUND(AVG(experience),2) AS average_experience,
            ROUND(AVG(salary),2) AS average_salary,
            MAX(salary) AS highest_salary,
            MIN(salary) AS lowest_salary
        FROM employees
    """)

    result = cursor.fetchone()

    conn.close()

    return {
        "Total Employees": result[0],
        "Average Experience": result[1],
        "Average Salary": result[2],
        "Highest Salary": result[3],
        "Lowest Salary": result[4]
    }


# =====================================================
# DEPARTMENT STATISTICS
# =====================================================

def department_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            d.department_name,
            COUNT(e.employee_id) AS total_employees
        FROM departments d
        LEFT JOIN employees e
            ON d.department_id = e.department_id
        GROUP BY d.department_id
        ORDER BY total_employees DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# =====================================================
# PROJECT STATISTICS
# =====================================================

def project_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT

            COUNT(*) AS total_projects,

            ROUND(AVG(required_hours),2) AS average_project_hours,

            MAX(required_hours) AS maximum_hours,

            MIN(required_hours) AS minimum_hours

        FROM projects
    """)

    result = cursor.fetchone()

    conn.close()

    return {

        "Total Projects": result[0],

        "Average Required Hours": result[1],

        "Maximum Hours": result[2],

        "Minimum Hours": result[3]

    }


# =====================================================
# PRIORITY STATISTICS
# =====================================================

def priority_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            priority,

            COUNT(*)

        FROM projects

        GROUP BY priority

    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# =====================================================
# ALLOCATION STATISTICS
# =====================================================

def allocation_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            SUM(allocated_hours),

            ROUND(AVG(allocated_hours),2),

            MAX(allocated_hours),

            MIN(allocated_hours)

        FROM allocations

    """)

    result = cursor.fetchone()

    conn.close()

    return {

        "Total Allocated Hours": result[0],

        "Average Allocation": result[1],

        "Maximum Allocation": result[2],

        "Minimum Allocation": result[3]

    }


# =====================================================
# TIMESHEET STATISTICS
# =====================================================

def timesheet_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            SUM(regular_hours),

            SUM(overtime_hours),

            SUM(total_hours),

            ROUND(AVG(total_hours),2)

        FROM timesheets

    """)

    result = cursor.fetchone()

    conn.close()

    return {

        "Regular Hours": result[0],

        "Overtime Hours": result[1],

        "Total Hours": result[2],

        "Average Daily Hours": result[3]

    }


# =====================================================
# EMPLOYEE UTILIZATION (SQL VERSION)
# =====================================================

def employee_utilization_sql():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            e.employee_name,

            IFNULL(SUM(a.allocated_hours),0)

        FROM employees e

        LEFT JOIN allocations a

        ON e.employee_id = a.employee_id

        GROUP BY e.employee_id

        ORDER BY SUM(a.allocated_hours) DESC

    """)

    rows = cursor.fetchall()

    conn.close()

    utilization = []

    WEEKLY_CAPACITY = 40

    for row in rows:

        allocated = row[1] if row[1] else 0

        utilization.append({

            "Employee": row[0],

            "Allocated Hours": allocated,

            "Available Hours": WEEKLY_CAPACITY - allocated,

            "Utilization %": round((allocated / WEEKLY_CAPACITY) * 100, 2)

        })

    return utilization


# =====================================================
# SKILL STATISTICS
# =====================================================

def skill_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            skill_name,

            COUNT(employee_id)

        FROM employee_skills

        GROUP BY skill_name

        ORDER BY COUNT(employee_id) DESC

    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# =====================================================
# COMPLETE DATABASE REPORT
# =====================================================

def database_summary():

    return {

        "Employee Statistics": employee_statistics(),

        "Project Statistics": project_statistics(),

        "Allocation Statistics": allocation_statistics(),

        "Timesheet Statistics": timesheet_statistics()

    }