"""
=========================================================
AI Optimization Report Generator
=========================================================

Generates a comprehensive report containing:

1. Employee Utilization
2. Workload Status
3. Deadline Risk
4. Hiring Recommendation
5. Optimization Score

Author : AI Workforce Optimization System
"""

import os
import pandas as pd

from optimization.optimizer import WorkforceOptimizer
from optimization.workload_balancer import WorkloadBalancer
from optimization.deadline_predictor import DeadlinePredictor
from optimization.hiring_recommender import HiringRecommender


OUTPUT_FOLDER = "output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


class AIOptimizationReport:

    def __init__(self):

        self.optimizer = WorkforceOptimizer()

        self.workload = WorkloadBalancer()

        self.deadline = DeadlinePredictor()

        self.hiring = HiringRecommender()

    # ---------------------------------------------------

    def generate(self):

        print("\nGenerating AI Optimization Report...\n")

        self.optimizer.predict_confidence()
        self.optimizer.calculate_score()

        data = self.optimizer.data.copy()

        data["confidence"] = (data["confidence"] * 100).round(2)

        data["optimization_score"] = (
                data["optimization_score"] * 100
        ).round(2)

        data["utilization"] = (
                data["utilization"] * 100
        ).round(2)

        data["availability_score"] = (
                data["availability_score"] * 100
        ).round(2)

        # ----------------------------------------------

        overloaded = self.workload.find_overloaded()

        data["Workload_Status"] = "Normal"

        overloaded_ids = overloaded["employee_id"].unique()

        data.loc[
            data["employee_id"].isin(overloaded_ids),
            "Workload_Status"
        ] = "Overloaded"

        # ----------------------------------------------

        deadline = self.deadline.predict()

        deadline = deadline.rename(columns={

            "Project ID": "project_id",

            "Employee ID": "employee_id",

            "Risk Score": "Risk_Score",

            "Risk Level": "Risk_Level"

        })

        data = data.merge(

            deadline,

            on=["employee_id", "project_id"],

            how="left"

        )

        # ----------------------------------------------

        hiring_score = self.hiring.hiring_needed()

        data["Hiring_Score"] = hiring_score

        # ----------------------------------------------

        report = data[

            [

                "employee_id",

                "project_id",

                "confidence",

                "optimization_score",

                "utilization",

                "availability_score",

                "Workload_Status",

                "Risk_Level",

                "Risk_Score",

                "Hiring_Score"

            ]

        ]

        report.to_csv(

            "output/AI_Optimization_Report.csv",

            index=False

        )

        print("Report Generated Successfully.\n")

        print(report.head())

        print("\nSaved At:")

        print("output/AI_Optimization_Report.csv")

        return report


if __name__ == "__main__":

    AIOptimizationReport().generate()