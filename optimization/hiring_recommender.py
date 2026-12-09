"""
=========================================================
AI Hiring Recommendation System
=========================================================

Analyzes workforce demand and recommends hiring based on:

1. Workload
2. Employee Utilization
3. Required Hours
4. Skill Gap
5. Department Demand

Author : AI Workforce Optimization System
"""

import pandas as pd


class HiringRecommender:

    def __init__(self,
                 dataset_path="output/processed_dataset.csv"):

        self.df = pd.read_csv(dataset_path)

    # ----------------------------------------------------

    def overall_statistics(self):

        total_employees = self.df["employee_id"].nunique()

        avg_utilization = self.df["utilization"].mean()

        overloaded = len(
            self.df[self.df["utilization"] >= 0.85]
        )

        available = len(
            self.df[self.df["utilization"] < 0.60]
        )

        total_required = self.df["required_hours"].sum()

        total_available = self.df["available_hours"].sum()

        return {

            "employees": total_employees,

            "avg_utilization": avg_utilization,

            "overloaded": overloaded,

            "available": available,

            "required_hours": total_required,

            "available_hours": total_available

        }

    # ----------------------------------------------------

    def skill_gap(self):

        if "skill_match" not in self.df.columns:
            return 0

        shortage = len(
            self.df[self.df["skill_match"] < 0.50]
        )

        return shortage

    # ----------------------------------------------------

    def hiring_needed(self):

        stats = self.overall_statistics()

        shortage = self.skill_gap()

        score = 0

        if stats["avg_utilization"] >= 0.85:
            score += 40

        elif stats["avg_utilization"] >= 0.70:
            score += 20

        if stats["required_hours"] > stats["available_hours"]:
            score += 30

        if stats["overloaded"] > stats["available"]:
            score += 20

        if shortage > 0:
            score += 10

        return min(score, 100)

    # ----------------------------------------------------

    def recommendation(self):

        stats = self.overall_statistics()

        hiring_score = self.hiring_needed()

        print("\n==========================================")
        print(" AI Hiring Recommendation")
        print("==========================================\n")

        print(f"Total Employees      : {stats['employees']}")
        print(f"Average Utilization  : {stats['avg_utilization']*100:.2f}%")
        print(f"Overloaded Employees : {stats['overloaded']}")
        print(f"Available Employees  : {stats['available']}")
        print(f"Required Hours       : {stats['required_hours']:.2f}")
        print(f"Available Hours      : {stats['available_hours']:.2f}")
        print(f"Skill Gap Records    : {self.skill_gap()}")
        print(f"Hiring Score         : {hiring_score}/100\n")

        print("Recommendation")

        if hiring_score >= 70:

            print("HIGH PRIORITY HIRING REQUIRED")
            print("- Recruit additional employees immediately.")
            print("- Prioritize experienced candidates.")
            print("- Hire employees with matching technical skills.")
            print("- Redistribute existing workload.")

        elif hiring_score >= 40:

            print("MODERATE HIRING REQUIRED")
            print("- Begin recruitment planning.")
            print("- Upskill existing employees.")
            print("- Balance project allocation.")

        else:

            print("NO IMMEDIATE HIRING REQUIRED")
            print("- Current workforce is sufficient.")
            print("- Continue monitoring workload.")
            print("- Improve employee utilization.")

    # ----------------------------------------------------

    def department_analysis(self):

        if "department_id" not in self.df.columns:
            return

        print("\n==========================================")
        print(" Department Hiring Analysis")
        print("==========================================\n")

        department = self.df.groupby("department_id").agg(

            Employees=("employee_id", "nunique"),

            Avg_Utilization=("utilization", "mean"),

            Required_Hours=("required_hours", "sum"),

            Available_Hours=("available_hours", "sum")

        )

        department["Hiring_Need"] = (

            department["Required_Hours"] >

            department["Available_Hours"]

        )

        print(department)

    # ----------------------------------------------------

    def project_analysis(self):

        print("\n==========================================")
        print(" Project Resource Analysis")
        print("==========================================\n")

        project = self.df.groupby("project_id").agg(

            Employees=("employee_id", "count"),

            Avg_Utilization=("utilization", "mean"),

            Required_Hours=("required_hours", "sum"),

            Available_Hours=("available_hours", "sum")

        )

        project["Additional_Resources"] = (

            project["Required_Hours"] >

            project["Available_Hours"]

        )

        print(project)


# --------------------------------------------------------

if __name__ == "__main__":

    recommender = HiringRecommender()

    recommender.recommendation()

    recommender.department_analysis()

    recommender.project_analysis()