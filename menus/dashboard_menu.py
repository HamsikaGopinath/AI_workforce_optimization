"""

from service.dashboard_service import DashboardService


def dashboard_menu():

    dashboard = DashboardService()

    while True:

        print("\n================================")
        print("         DASHBOARD MENU")
        print("================================")

        print("1. View AI Dashboard")
        print("2. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":

            dashboard.display_dashboard()

        elif choice == "2":

            break

        else:

            print("Invalid Choice")

            """

"""
menus/dashboard_menu.py
"""

from service.dashboard_service import show_dashboard


def dashboard_menu():

    while True:

        print("\n====== Dashboard ======")
        print("1. Display System Analytics & Workforce Metrics")
        print("2. Back")

        choice = input("\nEnter Choice : ").strip()

        if choice == "1":
            show_dashboard()

        elif choice == "2":
            break

        else:
            print("\nInvalid choice! Please try again.")