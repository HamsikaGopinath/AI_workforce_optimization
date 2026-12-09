from service.department_service import *


def department_menu():

    while True:

        print("\n====== Department Management ======")

        print("1. Add Department")
        print("2. View Departments")
        print("3. Update Department")
        print("4. Delete Department")
        print("5. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            add_department()

        elif choice == "2":
            view_departments()

        elif choice == "3":
            update_department()

        elif choice == "4":
            delete()

        elif choice == "5":
            break

        else:
            print("Invalid Choice")