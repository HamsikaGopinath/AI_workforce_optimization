"""
Train Allocation Prediction Model
"""

import os
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

DATASET = "output/processed_dataset.csv"
MODEL_PATH = "ml/models/allocation_model.pkl"

os.makedirs("ml/models", exist_ok=True)


def create_target(df):
    """
    Convert recommendation_score into a binary target.

    1 = Suitable for allocation
    0 = Not suitable
    """

    threshold = df["recommendation_score"].median()

    df["target"] = (
        df["recommendation_score"] >= threshold
    ).astype(int)

    return df


def train():

    print("\nLoading processed dataset...")

    df = pd.read_csv(DATASET)

    df = create_target(df)

    X = df.drop(columns=["target"])

    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.25,

        random_state=42,

        stratify=y

    )

    model = RandomForestClassifier(

        n_estimators=200,

        random_state=42

    )

    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    accuracy = accuracy_score(

        y_test,

        prediction

    )

    print("\nModel Accuracy")

    print(round(accuracy * 100, 2), "%")

    print("\nClassification Report\n")

    print(

        classification_report(

            y_test,

            prediction

        )

    )

    joblib.dump(

        model,

        MODEL_PATH

    )

    print("\nModel Saved")

    print(MODEL_PATH)


if __name__ == "__main__":

    train()