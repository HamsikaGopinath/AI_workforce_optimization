"""
AI Menu
"""

from service.ai_service import ai_dashboard


def ai_menu():

    while True:

        print("\n===================================")
        print("      AI Workforce Module")
        print("===================================")

        print("1. AI Employee Recommendation")
        print("2. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            ai_dashboard()

        elif choice == "2":
            break

        else:
            print("Invalid Choice")