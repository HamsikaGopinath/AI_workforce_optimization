"""
service/prediction_service.py
"""

import numpy as np
from datetime import datetime
from model.project import Project
from model.allocation import Allocation
from model.employee import Employee
from model.recommendation import Recommendation


def predict_project_risk(project_id):
    """
    Predicts project completion probability and risk of delay using AI/ML heuristics.
    """
    print(f"\n==================================================")
    print(f"   AI PROJECT RISK PREDICTION ENGINE (PROJECT ID: {project_id})")
    print(f"==================================================\n")

    project = Project.search(project_id)
    if not project:
        print(f"Error: Project ID {project_id} not found.")
        return

    proj_dict = dict(project)
    project_name = proj_dict.get("project_name", "Unknown Project")
    deadline_str = proj_dict.get("deadline", "")

    # Calculate days remaining
    days_left = 30  # Default assumption if no date string
    if deadline_str:
        try:
            d_date = datetime.strptime(deadline_str, "%Y-%m-%d")
            days_left = (d_date - datetime.now()).days
        except ValueError:
            pass

    allocations = Allocation.get_by_project(project_id)
    if not allocations:
        print("Warning: No employees currently allocated to this project.")
        print("Prediction: HIGH RISK OF DELAY (0% Progress Capacity)")
        return

    # Calculate team metrics
    match_scores = [dict(a).get("allocation_score", 0.5) for a in allocations]
    avg_match_score = float(np.mean(match_scores)) if match_scores else 0.5

    # Check team workloads
    overloaded_count = 0
    for alloc in allocations:
        emp = Employee.search(dict(alloc)["employee_id"])
        if emp:
            e_dict = dict(emp)
            curr = e_dict.get("current_allocated_hours", 0) or 0
            max_h = e_dict.get("max_hours_per_week", 40) or 40
            if curr > max_h:
                overloaded_count += 1

    # AI Feature Scoring
    # High skill match reduces risk; tight deadlines or overloaded staff increase risk
    risk_score = (1.0 - avg_match_score) * 40.0
    if days_left < 10:
        risk_score += 30.0
    if overloaded_count > 0:
        risk_score += (overloaded_count * 15.0)

    delay_risk_pct = round(min(max(risk_score, 5.0), 95.0), 2)
    completion_prob_pct = round(100.0 - delay_risk_pct, 2)

    risk_level = "LOW"
    if delay_risk_pct > 60:
        risk_level = "HIGH"
    elif delay_risk_pct > 30:
        risk_level = "MEDIUM"

    print(f" 📈 Project Name             : {project_name}")
    print(f" 🎯 On-Time Completion Prob  : {completion_prob_pct}%")
    print(f" ⚠️ Delay Risk Index          : {delay_risk_pct}% [{risk_level} RISK]")
    print(f" 👥 Team Skill Compatibility : {avg_match_score * 100:.1f}%")
    print(f" ⚡ Overloaded Team Members  : {overloaded_count}")

    # Log prediction into DB
    log_data = {
        "project_id": project_id,
        "recommendation_type": "AI_Prediction",
        "description": f"Risk Level: {risk_level} | Completion Prob: {completion_prob_pct}% | Delay Risk: {delay_risk_pct}%"
    }
    Recommendation.add(log_data)
    print("\nPrediction saved to Recommendations database successfully.")