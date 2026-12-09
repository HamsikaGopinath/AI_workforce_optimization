"""
=========================================================
AI Workforce Optimizer
=========================================================

Uses ML predictions together with workload analysis
to recommend the best employee for every project.

Priority:

1. Skill Match
2. Experience
3. ML Confidence
4. Workload
5. Availability
"""

import pandas as pd
import joblib

MODEL_PATH = "ml/models/allocation_model.pkl"
DATASET = "output/processed_dataset.csv"


class WorkforceOptimizer:
    import os
    import pandas as pd

    class WorkforceOptimizer:

        def __init__(self):
            # Path to dataset
            self.dataset_path = DATASET  # e.g., 'output/processed_dataset.csv'
            self.data = None

            # Only attempt to read if the file actually exists
            if os.path.exists(self.dataset_path):
                self.data = pd.read_csv(self.dataset_path)
            else:
                print(f"⚠️ Warning: Dataset '{self.dataset_path}' not found. Please run data preprocessing first.")
    # --------------------------------------------------

    def predict_confidence(self):

        probability = self.model.predict_proba(self.data)

        self.data["confidence"] = probability[:, 1]

    # --------------------------------------------------

    def calculate_score(self):

        self.data["optimization_score"] = (

                self.data["confidence"] * 0.45 +

                self.data["skill_match"] * 0.25 +

                self.data["experience"] * 0.15 +

                self.data["availability_score"] * 0.10 +

                (1 - self.data["utilization"]) * 0.05

        )

    # --------------------------------------------------

    def optimize_project(self, project_id):

        project = self.data[

            self.data["project_id"] == project_id

        ]

        if project.empty:

            print("Project not found")

            return

        best = project.sort_values(

            by="optimization_score",

            ascending=False

        )

        print("\n====================================")

        print("AI Optimized Recommendation")

        print("====================================")

        print(best[

            [

                "employee_id",

                "optimization_score",

                "confidence"

            ]

        ])

        print("\nBest Employee")

        print(best.iloc[0]["employee_id"])

        return best.iloc[0]

    # --------------------------------------------------

    def optimize_all_projects(self):

        self.predict_confidence()

        self.calculate_score()

        projects = self.data.project_id.unique()

        recommendations = []

        for project in projects:

            best = self.optimize_project(project)

            recommendations.append(best)

        return recommendations


if __name__ == "__main__":

    optimizer = WorkforceOptimizer()

    optimizer.optimize_all_projects()