from menus.prediction_menu import prediction_menu
from menus.main_menu import display_main_menu
from menus.department_menu import department_menu
from menus.manager_menu import manager_menu
from menus.employee_menu import employee_menu
from menus.project_menu import project_menu
from menus.allocation_menu import allocation_menu
from menus.skill_menu import skill_menu
from menus.optimization_menu import optimization_menu
from menus.dashboard_menu import dashboard_menu
from menus.reports_menu import report_menu
from menus.timesheet_menu import timesheet_menu
from menus.ai_menu import ai_menu


while True:

    choice = display_main_menu()
    if choice == "1":
        department_menu()

    elif choice == "2":
        manager_menu()

    elif choice == "3":
        employee_menu()

    elif choice == "4":
        project_menu()

    elif choice == "5":
        allocation_menu()

    elif choice == "6":
        allocation_menu()

    #elif choice == "6":
     #   skill_menu()

    elif choice == "7":
        timesheet_menu()

    elif choice == "8":
        report_menu()

    elif choice == "9":
        dashboard_menu()  # NEW

    elif choice == "10":
        prediction_menu()

    elif choice == "11":
        optimization_menu()

    elif choice == "12":
        print("Thank you for using AI Workforce Optimization Platform!")
        break

    else:
        print("Invalid choice!")