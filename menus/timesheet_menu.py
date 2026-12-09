"""
menus/timesheet_menu.py
"""

from service.timesheet_service import view_all_timesheets, generate_auto_timesheets


def timesheet_menu():

    while True:

        print("\n====== AI Timesheets Management ======")
        print("1. View All Timesheets")
        print("2. Regenerate Timesheets for Project")
        print("3. Back")

        choice = input("\nEnter Choice : ").strip()

        if choice == "1":
            view_all_timesheets()

        elif choice == "2":
            proj_id_input = input("Enter Project ID : ").strip()
            if proj_id_input.isdigit():
                generate_auto_timesheets(int(proj_id_input))
            else:
                print("Invalid Project ID.")

        elif choice == "3":
            break

        else:
            print("\nInvalid choice! Please try again.")