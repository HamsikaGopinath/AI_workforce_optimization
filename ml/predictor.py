"""
=========================================================
Allocation Prediction Module
AI Workforce Optimization System
=========================================================

Loads the trained ML model and predicts whether an
employee is suitable for project allocation.
"""

import os
import joblib
import pandas as pd

MODEL_PATH = "ml/models/allocation_model.pkl"
DATASET_PATH = "output/processed_dataset.csv"


# ======================================================
# Load Model
# ======================================================

def load_model():

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model not found.\nRun train_model.py first."
        )

    return joblib.load(MODEL_PATH)


# ======================================================
# Load Dataset
# ======================================================

def load_dataset():

    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(
            "Processed dataset not found."
        )

    return pd.read_csv(DATASET_PATH)


# ======================================================
# Predict All Employees
# ======================================================

def predict_all():

    print("\nLoading Model...")

    model = load_model()

    df = load_dataset()

    prediction = model.predict(df)

    probability = model.predict_proba(df)

    df["Prediction"] = prediction

    df["Confidence"] = probability[:, 1] * 100

    print("\nPrediction Results\n")

    print(
        df[
            [
                "employee_id",
                "project_id",
                "Prediction",
                "Confidence"
            ]
        ]
    )

    return df


# ======================================================
# Recommend Best Employee
# ======================================================

def recommend_best_employee(project_id):

    model = load_model()

    df = load_dataset()

    project_df = df[df["project_id"] == project_id].copy()

    if project_df.empty:

        print("\nNo data found for this project.")

        return

    prediction = model.predict(project_df)

    probability = model.predict_proba(project_df)

    project_df["Prediction"] = prediction

    project_df["Confidence"] = probability[:, 1] * 100

    suitable = project_df[
        project_df["Prediction"] == 1
    ]

    if suitable.empty:

        print("\nNo suitable employee found.")

        return

    best = suitable.sort_values(
        by="Confidence",
        ascending=False
    ).iloc[0]

    print("\n===================================")
    print(" Best Employee Recommendation")
    print("===================================")

    print("Employee ID :", int(best["employee_id"]))
    print("Project ID  :", int(best["project_id"]))
    print("Confidence  :", round(best["Confidence"], 2), "%")

    return best


# ======================================================
# Main
# ======================================================

if __name__ == "__main__":

    print("====================================")
    print(" AI Allocation Prediction System")
    print("====================================")

    predict_all()

    print("\n")

    pid = int(input("Enter Project ID : "))

    recommend_best_employee(pid)