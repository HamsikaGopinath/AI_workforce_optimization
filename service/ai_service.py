"""
=========================================================
AI Service
AI Workforce Optimization System
=========================================================

This service integrates the trained ML model with the
main application.

It provides:
1. AI recommendations
2. Employee ranking
3. Best employee suggestion
"""

from ml.predictor import recommend_best_employee


def ai_allocate_employee():

    print("\n========================================")
    print("      AI Resource Recommendation")
    print("========================================")

    try:
        project_id = int(input("Enter Project ID : "))

        result = recommend_best_employee(project_id)

        if result is None:
            print("\nNo recommendation available.")
            return

        print("\nRecommendation Completed Successfully.")

    except ValueError:
        print("Invalid Project ID")


def ai_dashboard():

    print("\n========================================")
    print("        AI Recommendation Dashboard")
    print("========================================")

    while True:

        print("\n1. Recommend Employee")
        print("2. Exit")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            ai_allocate_employee()

        elif choice == "2":
            break

        else:
            print("Invalid Choice")