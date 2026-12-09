from service.employee_service import *


def employee_menu():

    while True:

        print("\n====== Employee Management ======")

        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            update_employee()

        elif choice == "4":
            delete()

        elif choice == "5":
            break

        else:
            print("Invalid Choice")