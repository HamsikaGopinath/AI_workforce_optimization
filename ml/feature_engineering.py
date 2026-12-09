"""
=========================================================
Feature Engineering Module
AI Workforce Optimization System
=========================================================

This module prepares the raw dataset generated from the
database for Machine Learning.

Steps:
1. Load dataset
2. Handle missing values
3. Encode categorical features
4. Normalize numerical features
5. Create derived features
6. Save processed dataset
"""

import os
import joblib
import pandas as pd

from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import MinMaxScaler


RAW_DATASET = "output/dataset.csv"
PROCESSED_DATASET = "output/processed_dataset.csv"

MODEL_FOLDER = "ml/models"

os.makedirs(MODEL_FOLDER, exist_ok=True)


# =====================================================
# Load Dataset
# =====================================================

def load_dataset():

    if not os.path.exists(RAW_DATASET):
        raise FileNotFoundError(
            "dataset.csv not found.\nRun dataset_builder.py first."
        )

    df = pd.read_csv(RAW_DATASET)

    return df


# =====================================================
# Missing Values
# =====================================================

def handle_missing_values(df):

    numeric_columns = df.select_dtypes(include=["number"]).columns

    for column in numeric_columns:
        df[column] = df[column].fillna(df[column].median())

    categorical_columns = df.select_dtypes(include=["object"]).columns

    for column in categorical_columns:
        df[column] = df[column].fillna("Unknown")

    return df


# =====================================================
# Encode Categorical Columns
# =====================================================

def encode_features(df):

    encoders = {}

    categorical_columns = [

        "employee_name",
        "project_name",
        "project_priority"

    ]

    for column in categorical_columns:

        if column not in df.columns:
            continue

        encoder = LabelEncoder()

        df[column] = encoder.fit_transform(df[column])

        encoders[column] = encoder

        joblib.dump(
            encoder,
            f"{MODEL_FOLDER}/{column}_encoder.pkl"
        )

    return df, encoders


# =====================================================
# Deadline Pressure
# =====================================================

def create_deadline_pressure(df):

    pressure = []

    for days in df["deadline_days"]:

        if days <= 7:
            pressure.append(3)

        elif days <= 15:
            pressure.append(2)

        elif days <= 30:
            pressure.append(1)

        else:
            pressure.append(0)

    df["deadline_pressure"] = pressure

    return df


# =====================================================
# Availability Score
# =====================================================

def create_availability_score(df):

    score = []

    for utilization in df["utilization"]:

        score.append(max(0, 100 - utilization))

    df["availability_score"] = score

    return df


# =====================================================
# Overtime Flag
# =====================================================

def create_overtime_flag(df):

    df["overtime_flag"] = (

        df["overtime"] > 0

    ).astype(int)

    return df


# =====================================================
# Normalize Numerical Features
# =====================================================

def normalize_features(df):

    scaler = MinMaxScaler()

    numerical_columns = [

        "experience",

        "allocated_hours",

        "available_hours",

        "utilization",

        "required_hours",

        "deadline_days",

        "overtime",

        "recommendation_score",

        "availability_score"

    ]

    existing_columns = []

    for column in numerical_columns:

        if column in df.columns:
            existing_columns.append(column)

    df[existing_columns] = scaler.fit_transform(

        df[existing_columns]

    )

    joblib.dump(

        scaler,

        f"{MODEL_FOLDER}/scaler.pkl"

    )

    return df


# =====================================================
# Feature Selection
# =====================================================

def select_features(df):

    features = [

        "employee_id",

        "project_id",

        "skill_match",

        "experience",

        "allocated_hours",

        "available_hours",

        "utilization",

        "required_hours",

        "project_priority",

        "deadline_days",

        "deadline_pressure",

        "availability_score",

        "overtime",

        "overtime_flag",

        "recommendation_score"

    ]

    selected = []

    for feature in features:

        if feature in df.columns:
            selected.append(feature)

    return df[selected]


# =====================================================
# Save Dataset
# =====================================================

def save_dataset(df):

    df.to_csv(

        PROCESSED_DATASET,

        index=False

    )

    print("\nProcessed dataset saved successfully.")

    print(PROCESSED_DATASET)


# =====================================================
# Pipeline
# =====================================================

def engineer_features():

    print("\nLoading dataset...")

    df = load_dataset()

    print("Rows :", len(df))

    df = handle_missing_values(df)

    df, _ = encode_features(df)

    df = create_deadline_pressure(df)

    df = create_availability_score(df)

    df = create_overtime_flag(df)

    df = normalize_features(df)

    df = select_features(df)

    save_dataset(df)

    print("\nFeature Engineering Completed Successfully.")

    print(df.head())

    return df


# =====================================================
# Main
# =====================================================

if __name__ == "__main__":

    engineer_features()