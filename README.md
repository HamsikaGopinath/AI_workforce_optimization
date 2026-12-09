# AI Workforce Optimization Platform

A console-based, AI-powered workforce management and resource optimization system built with Python and SQLite. It helps organizations manage employees, projects, skills, and timesheets — and uses machine learning plus rule-based scoring to recommend the best employee for a project, balance workloads, predict delays, and generate reports.

## Features

- **Workforce Management** — Full CRUD for departments, managers, employees, projects, skills, and project requirements.
- **Resource Allocation** — Allocate employees to projects with an intelligent recommendation engine.
- **AI-Powered Recommendations** — Scores candidates using weighted factors:
  - Skill match — 40%
  - Availability — 30%
  - Current workload — 20%
  - Experience — 10%
- **AI Optimization** — Optimize single or all projects, balance workloads, predict deadlines, and generate hiring recommendations.
- **Automatic AI Allocation** — One-click allocation of employees to projects using the trained model.
- **AI Prediction** — Predict project completion and delay risk.
- **AI Timesheets** — Generate timesheet reports as PNG images.
- **Dashboard** — Visual charts for utilization and workforce metrics (matplotlib).
- **Reports** — Employee, project, utilization, and AI optimization reports in text/CSV format.
- **SQLite Database** — Lightweight embedded database, no server required.

## Tech Stack

| Layer        | Technology                              |
|--------------|-----------------------------------------|
| Language     | Python 3                                |
| Database     | SQLite (`sqlite3`, stdlib)              |
| ML           | scikit-learn (RandomForestClassifier)   |
| ML Ops       | joblib, pandas, numpy                   |
| Visualization| matplotlib                              |
| Imaging      | Pillow (timesheet PNGs)                 |
| Architecture | Layered: `menus → service → crud/model → database` |

## Project Structure

```
├── main.py                  # Application entry point & main menu loop
├── config.py                # Paths, DB config, thresholds, ML/optimization settings
├── constants.py             # Shared constants
├── run.bat                  # Windows launcher
│
├── menus/                   # Console UI menus
│   ├── main_menu.py         #   Top-level menu (12 options)
│   ├── department_menu.py
│   ├── manager_menu.py
│   ├── employee_menu.py
│   ├── project_menu.py
│   ├── allocation_menu.py
│   ├── timesheet_menu.py
│   ├── reports_menu.py
│   ├── dashboard_menu.py
│   ├── prediction_menu.py
│   └── optimization_menu.py
│
├── service/                 # Business logic layer
│   ├── allocation_service.py
│   ├── auto_allocation_service.py / auto_allocation_workflow.py
│   ├── optimization_service.py / optimization_engine.py
│   ├── prediction_service.py
│   ├── recommendation_service.py
│   ├── workload_service.py
│   ├── dashboard_service.py
│   ├── report_service.py
│   └── ... (employee, project, skill, timesheet, etc.)
│
├── crud/                    # Create / Read / Update / Delete helpers
├── model/                   # Data models (employee, project, allocation, ...)
├── database/
│   ├── db_connection.py     # SQLite connection (row factory, FK pragma)
│   ├── sql.py               # All CREATE TABLE statements
│   ├── initialize_db.py     # Creates all 11 tables
│   └── seed_and_export.py   # Sample data + CSV export
│
├── ml/                      # Machine learning pipeline
│   ├── dataset_builder.py
│   ├── feature_engineering.py
│   ├── preprocessing.py
│   ├── train_model.py       # Trains RandomForestClassifier
│   ├── predictor.py
│   ├── model_loader.py
│   └── models/              # Saved .pkl artifacts (model, scaler, encoders)
│
├── optimization/            # Optimizer, workload balancer, deadline predictor,
│                           # hiring recommender
├── analytics/               # SQL-based analytics queries
├── dashboard/               # Chart generation
├── reports/                 # Employee/project/utilization/AI reports
├── utils/                   # logger, validators
├── output/                  # Generated reports, graphs, timesheets (gitignored)
├── logs/                    # Application logs (gitignored)
└── dataset/                 # Dataset helpers
```

## Database Schema

SQLite database at `database/workforce.db` with 11 tables:

`departments`, `managers`, `employees`, `employee_skills`, `projects`, `project_skills`, `allocations`, `timesheets`, `attendance`, `recommendations`, `reports`

## Installation

```bash
# Clone the repository
git clone https://github.com/HamsikaGopinath/AI_workforce_optimization.git
cd AI_workforce_optimization

# Create and activate a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

## Setup

```bash
# 1. Initialize the database (creates all tables)
python database/initialize_db.py

# 2. (Optional) Load sample/seed data
python database/seed_and_export.py

# 3. (Optional) Train the ML allocation model
python ml/train_model.py
```

> The trained model artifacts are already included under `ml/models/` (`allocation_model.pkl`, `scaler.pkl`, and label encoders), so training is only needed if you want to retrain on new data. `train_model.py` expects a processed dataset at `output/processed_dataset.csv`.

## Running the Application

```bash
python main.py
```

Or on Windows, double-click `run.bat`.

### Main Menu

| #  | Option                  | Description                                  |
|----|-------------------------|----------------------------------------------|
| 1  | Department Management   | CRUD for departments                         |
| 2  | Manager Management      | CRUD for managers                            |
| 3  | Employee Management     | CRUD for employees & skills                  |
| 4  | Project Management      | CRUD for projects & required skills          |
| 5  | Resource Allocation     | Allocate employees, view workloads, get recommendations |
| 6  | Resource Allocation     | (same as 5)                                  |
| 7  | AI Timesheets           | Generate timesheet PNGs                      |
| 8  | Reports                 | Employee / project / utilization / AI reports & CSV export |
| 9  | Dashboard               | Visual workforce dashboard                   |
| 10 | AI Prediction           | Project completion & delay risk prediction   |
| 11 | AI Optimization         | Optimize projects, balance workload, hiring recommendations, auto-allocation |
| 12 | Exit                    | Quit the application                         |

## Configuration

All tunables live in `config.py`:

- **Paths** — `DATABASE_PATH`, output/report/graph/timesheet/dashboard folders
- **Capacity** — 8h/day, 5 days/week, 40h/week, 240h/month
- **Allocation weights** — skill / availability / workload / experience (must sum to 1.0)
- **Thresholds** — overload (90%), high (75%), medium (50%), bench (30%)
- **ML** — train/test split (0.2), random state (42), RandomForest toggle
- **Optimization** — rule-based scoring, constraint checking, OR-Tools & genetic algorithm toggles
- **Reports** — CSV and AI report generation toggles

## Output

Generated files are written to `output/` (gitignored):

- `reports/` — CSV and AI optimization reports
- `graphs/` — dashboard charts
- `timesheets/` — timesheet PNGs
- `dashboard/` — dashboard exports

Logs are written to `logs/`.

## Notes

- `database.db` / `database/workforce.db` are runtime artifacts and excluded via `.gitignore` — run `initialize_db.py` to recreate them.
- `ml/models/*.pkl` files are checked in so the app works out of the box; retrain with `ml/train_model.py` if needed.
