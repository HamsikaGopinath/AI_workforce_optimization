"""
Application Constants
"""

# ==========================
# Database Tables
# ==========================

DEPARTMENT_TABLE = "departments"
MANAGER_TABLE = "managers"
EMPLOYEE_TABLE = "employees"
EMPLOYEE_SKILL_TABLE = "employee_skills"
PROJECT_TABLE = "projects"
PROJECT_SKILL_TABLE = "project_skills"
ALLOCATION_TABLE = "allocations"
TIMESHEET_TABLE = "timesheets"
ATTENDANCE_TABLE = "attendance"
RECOMMENDATION_TABLE = "recommendations"
REPORT_TABLE = "reports"
SKILL_TABLE = "skills"
# ==========================
# Employee Status
# ==========================

ACTIVE = "Active"
INACTIVE = "Inactive"

# ==========================
# Project Status
# ==========================

ONGOING = "Ongoing"
COMPLETED = "Completed"
PENDING = "Pending"

# ==========================
# Working Hours
# ==========================

WORKING_HOURS_PER_DAY = 8
WORKING_DAYS_PER_WEEK = 5
DEFAULT_CAPACITY = WORKING_HOURS_PER_DAY * WORKING_DAYS_PER_WEEK