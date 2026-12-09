"""

from model.allocation import Allocation


def allocate_employee():

    print("\n====== Allocate Employee ======\n")

    allocation = {

        "employee_id": int(input("Employee ID : ")),

        "project_id": int(input("Project ID : ")),

        "allocated_hours": int(input("Allocated Hours : ")),

        "allocation_date": input("Allocation Date (YYYY-MM-DD): ")

    }

    allocation_id = Allocation.allocate(allocation)

    if allocation_id:
        print("\nAllocation Successful!")
        print(f"Allocation ID : {allocation_id}")

    else:
        print("\nAllocation Failed.")


def view_allocations():

    allocations = Allocation.view_all()

    if not allocations:
        print("No Allocations Found.")
        return

    print("\n====== Allocation List ======\n")

    for allocation in allocations:
        print(dict(allocation))

"""

"""
service/allocation_service.py
"""

import os
import numpy as np
import joblib
from sklearn.ensemble import RandomForestRegressor

from model.project import Project
from model.employee import Employee
from model.project_skill import ProjectSkill
from model.employee_skill import EmployeeSkill
from model.allocation import Allocation
from service.timesheet_service import generate_auto_timesheets

MODEL_PATH = "ml_models/resource_allocation_model.pkl"


def extract_skill_features(emp_id, proj_id):
    """
    Safely calculates skill match ratio and level difference
    between employee skills and project required skills.
    """
    from model.project_skill import ProjectSkill
    from model.skills import Skill  # or your employee skill model/crud function

    # 1. Fetch project required skills
    raw_p_skills = ProjectSkill.get_by_project(proj_id)
    project_skills = []

    if raw_p_skills:
        for p in raw_p_skills:
            if isinstance(p, dict):
                project_skills.append(p)
            elif hasattr(p, "keys"):
                project_skills.append(dict(p))
            elif isinstance(p, (tuple, list)) and len(p) >= 3:
                # Format: (id, project_id, skill_name, required_level)
                project_skills.append({
                    "skill_name": str(p[2]),
                    "required_level": int(p[3]) if len(p) > 3 else 5
                })

    if not project_skills:
        # If project has no skills listed, default to neutral score
        return 1.0, 0.0

    # 2. Fetch employee skills
    # Adjust this query or call depending on how employee skills are retrieved
    try:
        raw_e_skills = Skill.get_by_employee(emp_id) if hasattr(Skill, 'get_by_employee') else []
    except Exception:
        raw_e_skills = []

    employee_skills = {}
    if raw_e_skills:
        for e in raw_e_skills:
            if isinstance(e, dict):
                s_name = e.get("skill_name", "").lower()
                s_lvl = e.get("skill_level", 5)
            elif hasattr(e, "keys"):
                e_dict = dict(e)
                s_name = e_dict.get("skill_name", "").lower()
                s_lvl = e_dict.get("skill_level", 5)
            elif isinstance(e, (tuple, list)) and len(e) >= 3:
                s_name = str(e[2]).lower()
                s_lvl = int(e[3]) if len(e) > 3 else 5
            else:
                continue

            if s_name:
                employee_skills[s_name] = int(s_lvl) if str(s_lvl).isdigit() else 5

    # 3. Calculate match metrics
    matched_count = 0
    total_level_diff = 0

    for p_skill in project_skills:
        req_name = str(p_skill.get("skill_name", "")).lower()
        req_level = int(p_skill.get("required_level", 5))

        if req_name in employee_skills:
            matched_count += 1
            emp_level = employee_skills[req_name]
            total_level_diff += (emp_level - req_level)

    match_ratio = matched_count / len(project_skills) if project_skills else 0.0
    avg_level_diff = total_level_diff / len(project_skills) if project_skills else 0.0

    return match_ratio, avg_level_diff


def build_feature_vector(emp_dict, proj_dict):
    """
    Constructs the feature vector [X] for the ML model:
    [skill_match_ratio, level_diff, experience_gap, availability_ratio, workload_ratio, performance_score]
    """
    emp_id = emp_dict["employee_id"]
    proj_id = proj_dict["project_id"]

    skill_match_ratio, level_diff = extract_skill_features(emp_id, proj_id)

    emp_exp = emp_dict.get("experience", 0) or 0
    req_exp = proj_dict.get("required_experience", 0) or 0
    exp_gap = emp_exp - req_exp

    max_hrs = emp_dict.get("max_hours_per_week", 40) or 40
    curr_hrs = emp_dict.get("current_allocated_hours", 0) or 0
    available_hrs = max(0, max_hrs - curr_hrs)

    availability_ratio = available_hrs / max_hrs if max_hrs > 0 else 0.0
    workload_ratio = curr_hrs / max_hrs if max_hrs > 0 else 0.0
    perf_score = emp_dict.get("performance_score", 0.0) or 0.0

    feature_vector = [
        skill_match_ratio,
        level_diff,
        exp_gap,
        availability_ratio,
        workload_ratio,
        perf_score
    ]

    return feature_vector


def get_or_train_ml_model():
    """
    Loads pre-trained model or trains a bootstrap ML model on synthetic/historical data.
    """
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)

    # Train a baseline Random Forest model if no saved model exists
    print("[ML Engine] Initializing baseline Machine Learning model...")

    # Synthetic training data: [skill_match, level_diff, exp_gap, avail_ratio, workload_ratio, perf]
    X_train = np.array([
        [1.0,  2.0,  3.0, 1.0, 0.0, 4.5],  # Perfect match -> Target 0.95
        [0.8,  0.0,  1.0, 0.8, 0.2, 4.0],  # Strong match  -> Target 0.82
        [0.5, -2.0,  0.0, 0.5, 0.5, 3.0],  # Moderate match-> Target 0.50
        [0.2, -4.0, -2.0, 0.2, 0.8, 2.5],  # Poor match    -> Target 0.20
        [0.0, -5.0, -3.0, 0.0, 1.0, 1.0]   # Unsuitable    -> Target 0.05
    ])
    y_train = np.array([0.95, 0.82, 0.50, 0.20, 0.05])

    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    return model


def run_auto_allocation(project_id):
    """
    ML-Driven Automatic Resource Allocation Pipeline
    """
    print(f"\n==================================================")
    print(f"   AI ML AUTOMATED ALLOCATION (PROJECT ID: {project_id})")
    print(f"==================================================\n")

    project = Project.search(project_id)
    if not project:
        print(f"Error: Project ID {project_id} not found.")
        return

    proj_dict = dict(project)
    team_size_needed = proj_dict.get("team_size", 1) or 1
    req_exp = proj_dict.get("required_experience", 0) or 0
    req_hours = proj_dict.get("required_hours", 40) or 40

    employees = Employee.view_all()
    if not employees:
        print("No active employees found in system.")
        return

    # Load ML Model
    ml_model = get_or_train_ml_model()

    candidate_pool = []
    features_matrix = []

    for emp in employees:
        emp_dict = dict(emp)

        # 1. Hard Constraints (Pre-filtering before ML prediction)
        if emp_dict.get("status") != "Active":
            continue

        emp_exp = emp_dict.get("experience", 0) or 0
        if emp_exp < req_exp:
            continue

        max_hrs = emp_dict.get("max_hours_per_week", 40) or 40
        curr_hrs = emp_dict.get("current_allocated_hours", 0) or 0

        if curr_hrs >= max_hrs:
            continue  # Fully booked

        # 2. Build ML Feature Vector
        feature_vector = build_feature_vector(emp_dict, proj_dict)

        candidate_pool.append(emp_dict)
        features_matrix.append(feature_vector)

    if not candidate_pool:
        print("No employees passed hard constraint checks for this project.")
        return

    # 3. Predict Suitability Scores with ML Model
    X = np.array(features_matrix)
    predicted_scores = ml_model.predict(X)

    # 4. Rank Candidates
    ranked_candidates = []
    for idx, emp_dict in enumerate(candidate_pool):
        ml_score = float(predicted_scores[idx])
        ranked_candidates.append({
            "employee_id": emp_dict["employee_id"],
            "employee_name": emp_dict["employee_name"],
            "ml_score": ml_score,
            "allocated_hours": min(req_hours, (emp_dict.get("max_hours_per_week", 40) - emp_dict.get("current_allocated_hours", 0)))
        })

    ranked_candidates.sort(key=lambda x: x["ml_score"], reverse=True)

    # 5. Automatically Select Top N Candidates
    selected_employees = ranked_candidates[:team_size_needed]

    print("🤖 ML Candidate Ranking & Selection Results:")
    print("-" * 55)

    for cand in selected_employees:
        emp_id = cand["employee_id"]
        score_pct = max(0.0, min(cand["ml_score"] * 100, 100.0))

        print(f" ✓ Selected ID #{emp_id} | {cand['employee_name']} | ML Match Confidence: {score_pct:.2f}%")

        # Save to Allocations table
        allocation_record = {
            "employee_id": emp_id,
            "project_id": project_id,
            "allocated_hours": cand["allocated_hours"],
            "allocation_score": round(cand["ml_score"], 4),
            "allocation_status": "Allocated"
        }
        Allocation.add(allocation_record)

        # Update Employee's current allocated hours
        current = cand.get("allocated_hours", 0)
        Employee.update(emp_id, {"current_allocated_hours": current})

    print("-" * 55)
    print("\nAutomatic ML Allocation completed successfully!")

    # 6. Trigger Next Step in Workflow: Automatic Timesheet & PNG Generation
    generate_auto_timesheets(project_id)