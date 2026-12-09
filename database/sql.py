"""
database/sql.py

Contains all SQL CREATE TABLE statements
for the AI Workforce Optimization Platform.
"""

# ==========================================================
# DEPARTMENT TABLE
# ==========================================================

CREATE_DEPARTMENT_TABLE = """
CREATE TABLE IF NOT EXISTS departments (

    department_id INTEGER PRIMARY KEY AUTOINCREMENT,

    department_name TEXT NOT NULL UNIQUE,

    description TEXT

);
"""


# ==========================================================
# MANAGER TABLE
# ==========================================================

CREATE_MANAGER_TABLE = """
CREATE TABLE IF NOT EXISTS managers (
    manager_id INTEGER PRIMARY KEY AUTOINCREMENT,
    manager_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT,
    department_id INTEGER NOT NULL,
    experience INTEGER,
    salary REAL,
    joining_date TEXT,
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
);
"""


# ==========================================================
# EMPLOYEE TABLE
# ==========================================================

CREATE_EMPLOYEE_TABLE = """
CREATE TABLE IF NOT EXISTS employees (

    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,

    employee_name TEXT NOT NULL,

    email TEXT UNIQUE,

    phone TEXT,

    designation TEXT,

    department_id INTEGER,

    manager_id INTEGER,

    experience INTEGER,
    
    skills TEXT,
    
    max_hours_per_week INTEGER DEFAULT 40,
    current_allocated_hours INTEGER DEFAULT 0,

    performance_score REAL DEFAULT 0,

    salary REAL,

    joining_date TEXT,

    status TEXT DEFAULT 'Active',

    FOREIGN KEY(department_id)
        REFERENCES departments(department_id),

    FOREIGN KEY(manager_id)
        REFERENCES managers(manager_id)

);
"""


# ==========================================================
# EMPLOYEE SKILLS
# ==========================================================

CREATE_SKILL_TABLE = """
CREATE TABLE IF NOT EXISTS employee_skills (

    skill_id INTEGER PRIMARY KEY AUTOINCREMENT,

    employee_id INTEGER,

    skill_name TEXT,

    skill_level INTEGER CHECK(skill_level BETWEEN 1 AND 10),

    FOREIGN KEY(employee_id)
        REFERENCES employees(employee_id) ON DELETE CASCADE

);
"""


# ==========================================================
# PROJECT TABLE
# ==========================================================

CREATE_PROJECT_TABLE = """
CREATE TABLE IF NOT EXISTS projects (

    project_id INTEGER PRIMARY KEY AUTOINCREMENT,

    project_name TEXT NOT NULL,

    client_name TEXT,

    required_experience INTEGER,

    required_hours INTEGER,

    team_size INTEGER,

    budget REAL,

    manager_id INTEGER,

    start_date TEXT,

    deadline TEXT,

    priority TEXT,

    status TEXT DEFAULT 'Ongoing',

    FOREIGN KEY(manager_id)
        REFERENCES managers(manager_id)

);
"""

# ==========================================================
# PROJECT SKILLS
# ==========================================================

CREATE_PROJECT_SKILL_TABLE = """
CREATE TABLE IF NOT EXISTS project_skills(

    project_skill_id INTEGER PRIMARY KEY AUTOINCREMENT,

    project_id INTEGER NOT NULL,

    skill_name TEXT NOT NULL,

    required_level INTEGER CHECK(required_level BETWEEN 1 AND 10),

    FOREIGN KEY(project_id)
        REFERENCES projects(project_id)

);
"""


# ==========================================================
# ALLOCATION TABLE
# ==========================================================

CREATE_ALLOCATION_TABLE = """
CREATE TABLE IF NOT EXISTS allocations (

    allocation_id INTEGER PRIMARY KEY AUTOINCREMENT,

    employee_id INTEGER,

    project_id INTEGER,

    allocated_hours INTEGER,
    
    allocation_score REAL DEFAULT 0.0,

    allocation_start TEXT,
    
    allocation_end TEXT,

    allocation_status TEXT DEFAULT 'Allocated',

    FOREIGN KEY(employee_id)
        REFERENCES employees(employee_id),

    FOREIGN KEY(project_id)
        REFERENCES projects(project_id)

);
"""


# ==========================================================
# TIMESHEET TABLE
# ==========================================================

CREATE_TIMESHEETS_TABLE = """
CREATE TABLE IF NOT EXISTS timesheets(

    timesheet_id INTEGER PRIMARY KEY AUTOINCREMENT,

    employee_id INTEGER NOT NULL,

    project_id INTEGER NOT NULL,

    work_date DATE NOT NULL,

    task TEXT,

    regular_hours REAL DEFAULT 0,

    overtime_hours REAL DEFAULT 0,

    total_hours REAL DEFAULT 0,

    workload_percentage REAL DEFAULT 0,

    project_deadline DATE,

    project_status TEXT,

    generated_by TEXT DEFAULT 'AI',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(employee_id)
        REFERENCES employees(employee_id),

    FOREIGN KEY(project_id)
        REFERENCES projects(project_id)

);
"""


# ==========================================================
# ATTENDANCE TABLE
# ==========================================================

CREATE_ATTENDANCE_TABLE = """
CREATE TABLE IF NOT EXISTS attendance (

    attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,

    employee_id INTEGER,

    attendance_date TEXT,

    status TEXT,

    FOREIGN KEY(employee_id)
        REFERENCES employees(employee_id)

);
"""


# ==========================================================
# RECOMMENDATION TABLE
# ==========================================================

CREATE_RECOMMENDATION_TABLE = """
CREATE TABLE IF NOT EXISTS recommendations (
    recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    employee_id INTEGER,
    match_score REAL,
    recommendation_type TEXT,
    description TEXT,
    generated_on TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(project_id) REFERENCES projects(project_id),
    FOREIGN KEY(employee_id) REFERENCES employees(employee_id)
);
"""


# ==========================================================
# REPORT TABLE
# ==========================================================

CREATE_REPORT_TABLE = """
CREATE TABLE IF NOT EXISTS reports (

    report_id INTEGER PRIMARY KEY AUTOINCREMENT,

    report_name TEXT,
    
    project_id INTEGER,

    generated_on TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    report_path TEXT

);
"""