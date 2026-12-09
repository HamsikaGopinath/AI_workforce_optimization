"""
=========================================================
AI Workload Balancer
=========================================================

Detects overloaded employees and redistributes work
to employees with lower utilization.

Author : AI Workforce Optimization System
"""
import os
import sqlite3
import pandas as pd


class WorkloadBalancer:

    def __init__(self, dataset_path="output/processed_dataset.csv", db_path="database.db"):
        self.dataset_path = dataset_path
        self.db_path = db_path
        self.df = self._load_data()

    def _load_data(self):
        """Loads data from CSV dataset, falling back to SQLite database if missing."""
        if os.path.exists(self.dataset_path):
            try:
                df = pd.read_csv(self.dataset_path)
                if not df.empty and "utilization" in df.columns:
                    return df
            except Exception as e:
                print(f"⚠️ Warning: Error reading CSV dataset ({e}).")

        # Fallback: Query live database records directly if CSV does not exist
        if os.path.exists(self.db_path):
            try:
                conn = sqlite3.connect(self.db_path)
                query = """
                SELECT 
                    e.employee_id, 
                    a.project_id, 
                    CAST(e.current_allocated_hours AS REAL) / CAST(e.max_hours_per_week AS REAL) AS utilization
                FROM employees e
                LEFT JOIN allocations a ON e.employee_id = a.employee_id
                WHERE e.status = 'Active' AND e.max_hours_per_week > 0;
                """
                df = pd.read_sql_query(query, conn)
                conn.close()

                if not df.empty:
                    df["project_id"] = df["project_id"].fillna(0).astype(int)
                    return df
            except Exception as e:
                print(f"⚠️ Warning: Unable to fetch fallback data from SQLite ({e}).")

        print(f"⚠️ Warning: Dataset '{self.dataset_path}' not found and database has no records.")
        return pd.DataFrame(columns=["employee_id", "project_id", "utilization"])

    # -----------------------------------------------------

    def find_overloaded(self):
        if self.df.empty or "utilization" not in self.df.columns:
            return pd.DataFrame()

        overloaded = self.df[self.df["utilization"] >= 0.85]
        return overloaded

    # -----------------------------------------------------

    def find_available(self):
        if self.df.empty or "utilization" not in self.df.columns:
            return pd.DataFrame()

        available = self.df[self.df["utilization"] < 0.60]
        return available.sort_values(by="utilization")

    # -----------------------------------------------------

    def redistribute(self):
        if self.df.empty:
            print("\n⚠️ No data available to perform redistribution.")
            return pd.DataFrame()

        overloaded = self.find_overloaded()
        available = self.find_available()

        if overloaded.empty:
            print("\n✅ No overloaded employees found.")
            return pd.DataFrame()

        if available.empty:
            print("\n⚠️ No available employees found with capacity (< 60% load).")
            return pd.DataFrame()

        recommendations = []

        print("\n=======================================")
        print(" AI Workload Redistribution")
        print("=======================================\n")

        for _, overload in overloaded.iterrows():
            candidates = available[available["project_id"] == overload["project_id"]]

            if candidates.empty:
                continue

            best = candidates.iloc[0]

            recommendations.append({
                "Project ID": overload["project_id"],
                "Overloaded Employee": overload["employee_id"],
                "Suggested Employee": best["employee_id"],
                "Current Utilization": round(overload["utilization"] * 100, 2),
                "Suggested Utilization": round(best["utilization"] * 100, 2)
            })

        result = pd.DataFrame(recommendations)

        if result.empty:
            print("No matching project candidates found for redistribution.")
            return result

        print(result)
        return result

    # -----------------------------------------------------

    def workload_summary(self):
        print("\n================================")
        print(" Workforce Summary")
        print("================================")
        print()

        if self.df.empty or "utilization" not in self.df.columns:
            print("No workforce data currently loaded.")
            return

        print("Total Employees     :", self.df["employee_id"].nunique())
        # Add this right before self.df["project_id"].nunique()
        #print("Available columns:", self.df.columns.tolist())

        # Strip any unexpected leading/trailing whitespace from column names
        #self.df.columns = self.df.columns.str.strip()
        #print("Projects            :", self.df["project_id"].nunique())

        # Open workload_balancer.py around line 143 and change:
        # print("Projects            :", self.df["project_id"].nunique())

        # TO THIS:
        if "project_id" in self.df.columns:
            print("Projects            :", self.df["project_id"].nunique())
        elif "project_name" in self.df.columns:
            print("Projects            :", self.df["project_name"].nunique())
        else:
            print("Projects            : N/A (Column missing from dataset)")

        print("Average Utilization :", round(self.df["utilization"].mean() * 100, 2), "%")
        print("Highest Utilization :", round(self.df["utilization"].max() * 100, 2), "%")
        print("Lowest Utilization  :", round(self.df["utilization"].min() * 100, 2), "%")


# ---------------------------------------------------------

if __name__ == "__main__":
    balancer = WorkloadBalancer()
    balancer.workload_summary()
    balancer.redistribute()