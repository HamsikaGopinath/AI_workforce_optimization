"""
seed_and_export.py
Inserts initial seed data into database.db and exports CSV files to output/
"""

import os
import sqlite3
import pandas as pd

DB_PATH = os.path.join("database", "workforce.db")
OUTPUT_DIR = "output"

# SQL Statements containing your sample data
SEED_SQL = """
-- ==========================================================
-- 1. INSERT DEPARTMENTS
-- ==========================================================
INSERT OR REPLACE INTO departments (department_id, department_name, description) VALUES
(1, 'Engineering', 'Software development, DevOps, and cloud infrastructure construction.'),
(2, 'Data Science & AI', 'Machine learning engineering, predictive analytics, and LLM development.'),
(3, 'Product Management', 'Product lifecycle strategy, roadmapping, and user research.'),
(4, 'Design & UX', 'User interface design, experience mapping, and brand identity.'),
(5, 'Quality Assurance', 'Automated testing, continuous integration, and performance benchmarking.'),
(6, 'Operations & HR', 'Talent acquisition, resource scheduling, and workforce planning.');

-- ==========================================================
-- 2. INSERT MANAGERS
-- ==========================================================
INSERT OR REPLACE INTO managers (manager_id, manager_name, email, phone, department_id, experience, salary, joining_date) VALUES
(1, 'Alice Vance', 'alice.vance@company.com', '+1-555-0101', 1, 12, 145000.00, '2019-03-15'),
(2, 'Bob Sterling', 'bob.sterling@company.com', '+1-555-0102', 2, 10, 155000.00, '2020-01-10'),
(3, 'Clara Oswald', 'clara.oswald@company.com', '+1-555-0103', 3, 8, 125000.00, '2021-06-01'),
(4, 'David Miller', 'david.miller@company.com', '+1-555-0104', 4, 9, 118000.00, '2020-11-15'),
(5, 'Elena Rostova', 'elena.rostova@company.com', '+1-555-0105', 5, 11, 130000.00, '2018-08-22');

-- ==========================================================
-- 3. INSERT EMPLOYEES
-- ==========================================================
INSERT OR REPLACE INTO employees (employee_id, employee_name, email, phone, designation, department_id, manager_id, experience, skills, max_hours_per_week, current_allocated_hours, performance_score, salary, joining_date, status) VALUES
(1, 'Aaron Smith', 'aaron.smith@company.com', '+1-555-1001', 'Frontend Developer', 1, 1, 3, 'React, TypeScript, CSS', 40, 20, 4.2, 75000.00, '2022-01-15', 'Active'),
(2, 'Abigail Jones', 'abigail.jones@company.com', '+1-555-1002', 'Backend Developer', 1, 1, 5, 'Python, Django, PostgreSQL', 40, 40, 4.5, 90000.00, '2021-03-10', 'Active'),
(3, 'Adam Brown', 'adam.brown@company.com', '+1-555-1003', 'DevOps Engineer', 1, 1, 6, 'AWS, Docker, Kubernetes', 40, 35, 4.7, 105000.00, '2020-08-12', 'Active'),
(4, 'Alan Walker', 'alan.walker@company.com', '+1-555-1004', 'Mobile Developer', 1, 1, 4, 'Flutter, Dart, Firebase', 40, 0, 3.9, 82000.00, '2023-02-01', 'Active'),
(5, 'Albert Davis', 'albert.davis@company.com', '+1-555-1005', 'System Architect', 1, 1, 10, 'Java, Spring, Microservices', 40, 10, 4.9, 135000.00, '2019-11-01', 'Active'),
(6, 'Amanda Miller', 'amanda.miller@company.com', '+1-555-1006', 'Data Scientist', 2, 2, 4, 'Python, SQL, Scikit-Learn', 40, 30, 4.4, 98000.00, '2021-07-19', 'Active'),
(7, 'Amber Wilson', 'amber.wilson@company.com', '+1-555-1007', 'ML Engineer', 2, 2, 5, 'Python, PyTorch, MLOps', 40, 40, 4.6, 112000.00, '2021-01-11', 'Active'),
(8, 'Amy Moore', 'amy.moore@company.com', '+1-555-1008', 'Data Analyst', 2, 2, 2, 'SQL, Tableau, Excel', 40, 20, 4.1, 68000.00, '2023-05-15', 'Active'),
(9, 'Andrew Taylor', 'andrew.taylor@company.com', '+1-555-1009', 'Data Engineer', 2, 2, 6, 'Spark, Scala, Airflow', 40, 40, 4.3, 108000.00, '2020-10-05', 'Active'),
(10, 'Angela Anderson', 'angela.anderson@company.com', '+1-555-1010', 'AI Researcher', 2, 2, 8, 'Python, NLP, Transformers', 40, 15, 4.8, 128000.00, '2019-05-20', 'Active'),
(11, 'Anna Thomas', 'anna.thomas@company.com', '+1-555-1011', 'Product Manager', 3, 3, 5, 'Agile, Jira, Product Strategy', 40, 30, 4.2, 95000.00, '2021-09-01', 'Active'),
(12, 'Anthony Jackson', 'anthony.jackson@company.com', '+1-555-1012', 'Product Owner', 3, 3, 4, 'Scrum, Backlog Grooming', 40, 40, 4.0, 88000.00, '2022-04-18', 'Active'),
(13, 'Arthur White', 'arthur.white@company.com', '+1-555-1013', 'Business Analyst', 3, 3, 3, 'Requirements, BPMN', 40, 20, 3.8, 72000.00, '2023-01-10', 'Active'),
(14, 'Ashley Harris', 'ashley.harris@company.com', '+1-555-1014', 'UX Designer', 4, 4, 4, 'Figma, Wireframing, Research', 40, 30, 4.5, 80000.00, '2021-11-03', 'Active'),
(15, 'Austin Martin', 'austin.martin@company.com', '+1-555-1015', 'UI Designer', 4, 4, 3, 'Figma, Adobe XD, CSS', 40, 40, 4.1, 74000.00, '2022-08-24', 'Active'),
(16, 'Barbara Thompson', 'barbara.thompson@company.com', '+1-555-1016', 'Visual Designer', 4, 4, 5, 'Illustrator, Photoshop', 40, 10, 4.3, 83000.00, '2021-02-14', 'Active'),
(17, 'Benjamin Garcia', 'benjamin.garcia@company.com', '+1-555-1017', 'QA Engineer', 5, 5, 3, 'Selenium, Java, Testing', 40, 30, 4.0, 70000.00, '2022-06-01', 'Active'),
(18, 'Beverly Martinez', 'beverly.martinez@company.com', '+1-555-1018', 'Automation Lead', 5, 5, 7, 'Cypress, JavaScript, CI/CD', 40, 40, 4.6, 96000.00, '2020-03-12', 'Active'),
(19, 'Billy Robinson', 'billy.robinson@company.com', '+1-555-1019', 'Performance Tester', 5, 5, 5, 'JMeter, LoadRunner', 40, 20, 4.2, 85000.00, '2021-10-10', 'Active'),
(20, 'Brandon Clark', 'brandon.clark@company.com', '+1-555-1020', 'HR Specialist', 6, NULL, 4, 'Recruiting, Onboarding', 40, 0, 4.3, 65000.00, '2022-02-28', 'Active'),
(21, 'Brenda Rodriguez', 'brenda.rodriguez@company.com', '+1-555-1021', 'Frontend Developer', 1, 1, 2, 'React, HTML, CSS', 40, 25, 3.8, 62000.00, '2023-07-01', 'Active'),
(22, 'Brian Lewis', 'brian.lewis@company.com', '+1-555-1022', 'Backend Developer', 1, 1, 4, 'Node.js, Express, MongoDB', 40, 20, 4.1, 84000.00, '2022-03-15', 'Active'),
(23, 'Bruce Lee', 'bruce.lee@company.com', '+1-555-1023', 'Security Engineer', 1, 1, 6, 'Penetration Testing, OWASP', 40, 15, 4.7, 110000.00, '2021-05-19', 'Active'),
(24, 'Carl Walker', 'carl.walker@company.com', '+1-555-1024', 'Cloud Engineer', 1, 1, 5, 'Azure, Terraform', 40, 30, 4.4, 98000.00, '2021-12-05', 'Active'),
(25, 'Carol Hall', 'carol.hall@company.com', '+1-555-1025', 'Frontend Developer', 1, 1, 6, 'Vue.js, JavaScript', 40, 40, 4.3, 92000.00, '2020-07-22', 'Active'),
(26, 'Catherine Allen', 'catherine.allen@company.com', '+1-555-1026', 'Data Scientist', 2, 2, 3, 'Python, R, Statistics', 40, 35, 4.0, 89000.00, '2022-10-01', 'Active'),
(27, 'Charles Young', 'charles.young@company.com', '+1-555-1027', 'ML Engineer', 2, 2, 4, 'Python, TensorFlow', 40, 20, 4.2, 102000.00, '2022-01-20', 'Active'),
(28, 'Charlotte Hernandez', 'charlotte.hernandez@company.com', '+1-555-1028', 'Data Architect', 2, 2, 9, 'SQL, NoSQL, Modeling', 40, 10, 4.8, 140000.00, '2019-04-11', 'Active'),
(29, 'Christine King', 'christine.king@company.com', '+1-555-1029', 'BI Developer', 2, 2, 5, 'PowerBI, SSIS, SQL', 40, 40, 4.3, 87000.00, '2021-06-14', 'Active'),
(30, 'Christopher Wright', 'christopher.wright@company.com', '+1-555-1030', 'Data Analyst', 2, 2, 3, 'Python, Excel, Tableau', 40, 0, 3.7, 70000.00, '2023-03-23', 'Active'),
(31, 'Clarence Lopez', 'clarence.lope@company.com', '+1-555-1031', 'Product Manager', 3, 3, 7, 'Agile, Roadmap, SaaS', 40, 20, 4.5, 115000.00, '2020-02-17', 'Active'),
(32, 'Daniel Hill', 'daniel.hill@company.com', '+1-555-1032', 'Scrum Master', 3, 3, 5, 'Scrum, Agile Coaching', 40, 40, 4.2, 90000.00, '2021-08-09', 'Active'),
(33, 'David Scott', 'david.scott@company.com', '+1-555-1033', 'UX Researcher', 4, 4, 3, 'Interviews, Usability Testing', 40, 25, 4.1, 76000.00, '2022-11-12', 'Active'),
(34, 'Debra Green', 'debra.green@company.com', '+1-555-1034', 'UI Designer', 4, 4, 5, 'Figma, Design Systems', 40, 30, 4.4, 85000.00, '2021-05-05', 'Active'),
(35, 'Dennis Adams', 'dennis.adams@company.com', '+1-555-1035', 'QA Automation Engineer', 5, 5, 4, 'Playwright, TypeScript', 40, 40, 4.3, 82000.00, '2022-02-02', 'Active'),
(36, 'Diana Baker', 'diana.baker@company.com', '+1-555-1036', 'Manual Tester', 5, 5, 2, 'Test Cases, Bug Tracking', 40, 15, 3.9, 58000.00, '2023-08-19', 'Active'),
(37, 'Diane Gonzalez', 'diane.gonzalez@company.com', '+1-555-1037', 'Operations Lead', 6, NULL, 8, 'Logistics, Resource Planning', 40, 0, 4.6, 92000.00, '2019-09-05', 'Active'),
(38, 'Donald Nelson', 'donald.nelson@company.com', '+1-555-1038', 'Backend Developer', 1, 1, 3, 'Go, Microservices', 40, 20, 4.0, 78000.00, '2022-09-30', 'Active'),
(39, 'Douglas Carter', 'douglas.carter@company.com', '+1-555-1039', 'Fullstack Developer', 1, 1, 5, 'React, Node.js, SQL', 40, 40, 4.5, 96000.00, '2021-04-14', 'Active'),
(40, 'Edward Mitchell', 'edward.mitchell@company.com', '+1-555-1040', 'Frontend Developer', 1, 1, 4, 'Angular, TypeScript', 40, 30, 4.1, 80000.00, '2022-05-25', 'Active'),
(41, 'Eliza Perez', 'eliza.perez@company.com', '+1-555-1041', 'ML Engineer', 2, 2, 3, 'Python, NLP', 40, 35, 4.3, 95000.00, '2022-07-11', 'Active'),
(42, 'Elizabeth Roberts', 'elizabeth.roberts@company.com', '+1-555-1042', 'Data Scientist', 2, 2, 6, 'Python, Computer Vision', 40, 20, 4.6, 118000.00, '2020-12-01', 'Active'),
(43, 'Emily Turner', 'emily.turner@company.com', '+1-555-1043', 'Product Manager', 3, 3, 3, 'Agile, Analytics', 40, 40, 4.0, 83000.00, '2022-10-15', 'Active'),
(44, 'Emma Phillips', 'emma.phillips@company.com', '+1-555-1044', 'UX Designer', 4, 4, 2, 'Figma, Wireframes', 40, 20, 4.2, 68000.00, '2023-04-01', 'Active'),
(45, 'Eric Campbell', 'eric.campbell@company.com', '+1-555-1045', 'QA Engineer', 5, 5, 3, 'API Testing, Postman', 40, 30, 4.1, 71000.00, '2022-11-20', 'Active'),
(46, 'Ernest Parker', 'ernest.parker@company.com', '+1-555-1046', 'Backend Developer', 1, 1, 7, 'Java, AWS', 40, 20, 4.4, 110000.00, '2020-05-18', 'Active'),
(47, 'Eva Evans', 'eva.evans@company.com', '+1-555-1047', 'Data Engineer', 2, 2, 4, 'Python, Snowflake', 40, 40, 4.2, 94000.00, '2022-02-10', 'Active'),
(48, 'Evelyn Edwards', 'evelyn.edwards@company.com', '+1-555-1048', 'UI Designer', 4, 4, 4, 'Figma, Prototyping', 40, 15, 4.3, 79000.00, '2021-08-22', 'Active'),
(49, 'Florence Collins', 'florence.collins@company.com', '+1-555-1049', 'QA Automation Lead', 5, 5, 6, 'Selenium, Python', 40, 25, 4.5, 102000.00, '2020-09-15', 'Active'),
(50, 'Frances Stewart', 'frances.stewart@company.com', '+1-555-1050', 'HR Generalist', 6, NULL, 3, 'Employee Relations', 40, 0, 4.0, 60000.00, '2023-01-05', 'Active');

-- ==========================================================
-- 4. INSERT PROJECTS
-- ==========================================================
INSERT OR REPLACE INTO projects (project_id, project_name, client_name, required_experience, required_hours, team_size, budget, manager_id, start_date, deadline, priority, status) VALUES
(1, 'E-Commerce Platform Rebuild', 'Alpha Retail Corp', 4, 160, 5, 120000.00, 1, '2026-01-10', '2026-06-30', 'High', 'Ongoing'),
(2, 'Cloud Migration Phase 2', 'Beta Financials', 5, 120, 4, 95000.00, 1, '2026-02-15', '2026-08-15', 'Medium', 'Ongoing'),
(3, 'Predictive Churn Engine', 'Telco Stream Inc', 5, 200, 4, 150000.00, 2, '2026-01-05', '2026-05-30', 'High', 'Ongoing'),
(4, 'Enterprise LLM Bot', 'Global Logistics', 6, 240, 5, 210000.00, 2, '2026-03-01', '2026-11-30', 'High', 'Ongoing'),
(5, 'SaaS Analytics Dashboard', 'SaaSify Ltd', 3, 100, 3, 60000.00, 3, '2026-02-01', '2026-05-15', 'Medium', 'Ongoing'),
(6, 'Mobile Banking App UX', 'Apex Bank', 4, 140, 3, 85000.00, 4, '2026-01-20', '2026-07-20', 'High', 'Ongoing'),
(7, 'Design System Alignment', 'Internal Product', 2, 80, 2, 30000.00, 4, '2026-04-01', '2026-08-01', 'Low', 'Ongoing'),
(8, 'Automated Regression Suite', 'Delta Healthcare', 4, 150, 4, 75000.00, 5, '2026-01-15', '2026-06-15', 'Medium', 'Ongoing'),
(9, 'API Security Hardening', 'SecurePay Inc', 5, 90, 2, 55000.00, 1, '2026-03-15', '2026-06-15', 'High', 'Ongoing'),
(10, 'Data Pipeline Upgrade', 'Media Group', 4, 130, 3, 70000.00, 2, '2026-02-20', '2026-07-31', 'Medium', 'Ongoing');

-- ==========================================================
-- 5. INSERT PROJECT SKILLS
-- ==========================================================
INSERT OR REPLACE INTO project_skills (project_id, skill_name, required_level) VALUES
(1, 'React', 8), (1, 'TypeScript', 7), (1, 'CSS', 6), (1, 'Node.js', 7),
(2, 'AWS', 8), (2, 'Docker', 7), (2, 'Kubernetes', 6), (2, 'Terraform', 7),
(3, 'Python', 8), (3, 'SQL', 8), (3, 'Scikit-Learn', 7), (3, 'Tableau', 6),
(4, 'PyTorch', 9), (4, 'Python', 9), (4, 'Transformers', 8), (4, 'NLP', 8),
(5, 'Vue.js', 7), (5, 'JavaScript', 7), (5, 'PowerBI', 8), (5, 'SQL', 6),
(6, 'Figma', 9), (6, 'Wireframing', 8), (6, 'Usability Testing', 7), (6, 'Design Systems', 8),
(7, 'Figma', 7), (7, 'Adobe XD', 6), (7, 'Prototyping', 7), (7, 'CSS', 5),
(8, 'Selenium', 8), (8, 'Java', 7), (8, 'Cypress', 7), (8, 'CI/CD', 6),
(9, 'Penetration Testing', 8), (9, 'OWASP', 9), (9, 'Go', 7), (9, 'Java', 7),
(10, 'Spark', 8), (10, 'Scala', 7), (10, 'Airflow', 8), (10, 'Snowflake', 7);
"""

def seed_database_and_export_csv():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("\n========================================================")
    print(" 🚀 SEEDING DATABASE & GENERATING CSV FILES")
    print("========================================================\n")

    # Step 1: Execute SQL inserts
    try:
        cursor.executescript(SEED_SQL)
        conn.commit()
        print(" ✓ Successfully inserted sample data into database tables.")
    except Exception as e:
        print(f" ❌ Database Seeding Error: {e}")
        conn.close()
        return

    # Step 2: Export primary processed_dataset.csv for AI Optimization
    dataset_query = """
    SELECT 
        employee_id,
        department_id,
        experience,
        performance_score,
        max_hours_per_week,
        current_allocated_hours,
        CAST(current_allocated_hours AS REAL) / CAST(max_hours_per_week AS REAL) AS utilization,
        skills
    FROM employees;
    """
    df_processed = pd.read_sql_query(dataset_query, conn)
    processed_csv_path = os.path.join(OUTPUT_DIR, "processed_dataset.csv")
    df_processed.to_csv(processed_csv_path, index=False)
    print(f" ✓ Generated AI Engine Dataset -> {processed_csv_path}")

    # Step 3: Export raw table CSVs
    tables = ["departments", "managers", "employees", "projects", "project_skills"]
    for table in tables:
        try:
            df = pd.read_sql_query(f"SELECT * FROM {table}", conn)
            file_path = os.path.join(OUTPUT_DIR, f"{table}.csv")
            df.to_csv(file_path, index=False)
            print(f" ✓ Exported Table CSV -> {file_path}")
        except Exception as e:
            print(f" ⚠️ Could not export table '{table}': {e}")

    conn.close()
    print("\n========================================================")
    print(" ✅ DATABASE SEEDING & CSV GENERATION COMPLETED!")
    print("========================================================\n")

if __name__ == "__main__":
    seed_database_and_export_csv()