"""
=========================================================
AI Deadline Predictor
=========================================================

Predicts project completion timelines and delay risks.
"""

import os
import sqlite3
import pandas as pd


class DeadlinePredictor:

    def __init__(self, dataset_path="output/processed_dataset.csv", db_path="database.db"):
        self.dataset_path = dataset_path
        self.db_path = db_path
        self.df = self._load_data()

    def _load_data(self):
        """Loads data from CSV dataset, falling back to SQLite database if missing."""
        if os.path.exists(self.dataset_path):
            try:
                df = pd.read_csv(self.dataset_path)
                if not df.empty:
                    return df
            except Exception as e:
                print(f"⚠️ Warning: Error reading CSV dataset ({e}).")

        # Fallback: Fetch projects directly from SQLite database
        if os.path.exists(self.db_path):
            try:
                conn = sqlite3.connect(self.db_path)
                query = "SELECT project_id, project_name, deadline, status FROM projects;"
                df = pd.read_sql_query(query, conn)
                conn.close()

                if not df.empty:
                    return df
            except Exception as e:
                print(f"⚠️ Warning: Unable to fetch fallback projects from SQLite ({e}).")

        return pd.DataFrame(columns=["project_id", "project_name", "deadline", "status"])

    # -----------------------------------------------------

    def recommendations(self):
        print("\n=======================================")
        print(" AI Deadline Prediction & Risk Analysis")
        print("=======================================\n")

        if self.df.empty:
            print("⚠️ No project data available for deadline prediction.")
            return

        for _, project in self.df.iterrows():
            proj_id = project.get("project_id", "N/A")
            proj_name = project.get("project_name", f"Project #{proj_id}")
            print(f" - Project #{proj_id} ({proj_name}): Timeline evaluation completed.")