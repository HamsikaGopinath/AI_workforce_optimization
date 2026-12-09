"""


Project Configuration File
AI-Powered Intelligent Workforce Optimization Platform


import os

# ---------------------------------------------------
# Project Paths
# ---------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_FOLDER = os.path.join(BASE_DIR, "database")

DATASET_FOLDER = os.path.join(BASE_DIR, "dataset")

OUTPUT_FOLDER = os.path.join(BASE_DIR, "output")

REPORT_FOLDER = os.path.join(OUTPUT_FOLDER, "reports")

GRAPH_FOLDER = os.path.join(OUTPUT_FOLDER, "graphs")

TIMESHEET_FOLDER = os.path.join(OUTPUT_FOLDER, "timesheets")

DASHBOARD_FOLDER = os.path.join(OUTPUT_FOLDER, "dashboard")

# ---------------------------------------------------
# Database
# ---------------------------------------------------

DATABASE_NAME = "workforce.db"

DATABASE_PATH = os.path.join(DATABASE_FOLDER, DATABASE_NAME)

# ---------------------------------------------------
# Company Information
# ---------------------------------------------------

COMPANY_NAME = "AI Workforce Optimization Platform"

WORKING_HOURS_PER_DAY = 8

WORKING_DAYS_PER_WEEK = 5

DEFAULT_WEEKLY_CAPACITY = (
    WORKING_HOURS_PER_DAY * WORKING_DAYS_PER_WEEK
)

# ---------------------------------------------------
# Thresholds
# ---------------------------------------------------

OVERLOAD_THRESHOLD = 90

BENCH_THRESHOLD = 30

MANAGER_MAX_EMPLOYEES = 10

# ---------------------------------------------------
# ML Settings
# ---------------------------------------------------

TRAIN_TEST_SPLIT = 0.2

RANDOM_STATE = 42

MAX_WEEKLY_HOURS = 40
DEFAULT_PERFORMANCE_SCORE = 80
OUTPUT_FOLDER = "output"
REPORT_FOLDER = "reports"

# ---------------------------------------------------
# Create Required Output Folders
# ---------------------------------------------------

folders = [
    OUTPUT_FOLDER,
    REPORT_FOLDER,
    GRAPH_FOLDER,
    TIMESHEET_FOLDER,
    DASHBOARD_FOLDER,
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

    """

"""
config.py

Project Configuration
AI-Powered Intelligent Workforce Optimization Platform
"""

import os

# ==========================================================
# PROJECT PATHS
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_FOLDER = os.path.join(BASE_DIR, "database")
DATASET_FOLDER = os.path.join(BASE_DIR, "dataset")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "output")

REPORT_FOLDER = os.path.join(OUTPUT_FOLDER, "reports")
GRAPH_FOLDER = os.path.join(OUTPUT_FOLDER, "graphs")
TIMESHEET_FOLDER = os.path.join(OUTPUT_FOLDER, "timesheets")
DASHBOARD_FOLDER = os.path.join(OUTPUT_FOLDER, "dashboard")

MODEL_FOLDER = os.path.join(BASE_DIR, "ml", "saved_models")

LOG_FOLDER = os.path.join(BASE_DIR, "logs")

# ==========================================================
# DATABASE
# ==========================================================

DATABASE_NAME = "workforce.db"
DATABASE_PATH = os.path.join(DATABASE_FOLDER, DATABASE_NAME)

# ==========================================================
# COMPANY INFORMATION
# ==========================================================

COMPANY_NAME = "AI Workforce Optimization Platform"

# ==========================================================
# WORKING CAPACITY
# ==========================================================

# Standard working hours (fixed company policy)

MAX_DAILY_HOURS = 8

WORKING_DAYS_PER_WEEK = 5

MAX_WEEKLY_HOURS = 40

WORKING_WEEKS_PER_MONTH = 6

MAX_MONTHLY_HOURS = 240

OVERTIME_LIMIT_PER_DAY = 2

# ==========================================================
# AI ALLOCATION WEIGHTS
# ==========================================================

SKILL_WEIGHT = 0.40

AVAILABILITY_WEIGHT = 0.30

WORKLOAD_WEIGHT = 0.20

EXPERIENCE_WEIGHT = 0.10

# (Weights should always add up to 1.0)

TOTAL_WEIGHT = (
    SKILL_WEIGHT
    + AVAILABILITY_WEIGHT
    + WORKLOAD_WEIGHT
    + EXPERIENCE_WEIGHT
)

# ==========================================================
# WORKLOAD THRESHOLDS
# ==========================================================

OVERLOAD_THRESHOLD = 90

HIGH_WORKLOAD_THRESHOLD = 75

MEDIUM_WORKLOAD_THRESHOLD = 50

BENCH_THRESHOLD = 30

# ==========================================================
# PROJECT SETTINGS
# ==========================================================

ALLOW_MULTI_PROJECT = True

MAX_PROJECTS_PER_EMPLOYEE = 5

DEFAULT_TEAM_SIZE = 1

DEFAULT_PROJECT_PRIORITY = "Medium"

# ==========================================================
# MANAGER SETTINGS
# ==========================================================

MANAGER_MAX_EMPLOYEES = 10

# ==========================================================
# PERFORMANCE SETTINGS
# ==========================================================

DEFAULT_PERFORMANCE_SCORE = 80

MIN_EXPERIENCE = 0

MAX_SKILL_LEVEL = 10

MIN_SKILL_LEVEL = 1

# ==========================================================
# MACHINE LEARNING SETTINGS
# ==========================================================

TRAIN_TEST_SPLIT = 0.20

RANDOM_STATE = 42

MODEL_NAME = "allocation_model.pkl"

ENABLE_RANDOM_FOREST = True

# ==========================================================
# OPTIMIZATION SETTINGS
# ==========================================================

ENABLE_RULE_BASED_SCORING = True

ENABLE_CONSTRAINT_CHECKING = True

ENABLE_OR_TOOLS = False

ENABLE_GENETIC_ALGORITHM = False

# ==========================================================
# TIMESHEET SETTINGS
# ==========================================================

GENERATE_AI_TIMESHEETS = True

TIMESHEET_IMAGE_WIDTH = 1000

TIMESHEET_IMAGE_HEIGHT = 1400

DEFAULT_TIMESHEET_FONT_SIZE = 24

# ==========================================================
# DASHBOARD SETTINGS
# ==========================================================

DEFAULT_CHART_WIDTH = 10

DEFAULT_CHART_HEIGHT = 6

ENABLE_DASHBOARD = True

# ==========================================================
# REPORT SETTINGS
# ==========================================================

GENERATE_PDF_REPORTS = False

GENERATE_CSV_REPORTS = True

GENERATE_AI_REPORTS = True

# ==========================================================
# FILE NAMES
# ==========================================================

EMPLOYEE_REPORT = "employee_report.csv"

PROJECT_REPORT = "project_report.csv"

UTILIZATION_REPORT = "utilization_report.csv"

AI_REPORT = "ai_optimization_report.csv"

# ==========================================================
# STATUS VALUES
# ==========================================================

EMPLOYEE_STATUS_ACTIVE = "Active"

EMPLOYEE_STATUS_INACTIVE = "Inactive"

PROJECT_STATUS_ONGOING = "Ongoing"

PROJECT_STATUS_COMPLETED = "Completed"

PROJECT_STATUS_PENDING = "Pending"

ALLOCATION_STATUS_ALLOCATED = "Allocated"

ALLOCATION_STATUS_COMPLETED = "Completed"

# ==========================================================
# DATE FORMAT
# ==========================================================

DATE_FORMAT = "%Y-%m-%d"

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

# ==========================================================
# CREATE REQUIRED FOLDERS
# ==========================================================

REQUIRED_FOLDERS = [
    DATABASE_FOLDER,
    DATASET_FOLDER,
    OUTPUT_FOLDER,
    REPORT_FOLDER,
    GRAPH_FOLDER,
    TIMESHEET_FOLDER,
    DASHBOARD_FOLDER,
    MODEL_FOLDER,
    LOG_FOLDER,
]

for folder in REQUIRED_FOLDERS:
    os.makedirs(folder, exist_ok=True)

# ==========================================================
# CONFIGURATION VALIDATION
# ==========================================================

assert abs(TOTAL_WEIGHT - 1.0) < 0.001, \
    "AI Allocation weights must sum to 1.0"