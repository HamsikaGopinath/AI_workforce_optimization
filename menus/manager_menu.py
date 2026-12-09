from service.manager_service import *


def manager_menu():

    while True:

        print("\n====== Manager Management ======")

        print("1. Add Manager")
        print("2. View Managers")
        print("3. Update Manager")
        print("4. Delete Manager")
        print("5. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            add_manager()

        elif choice == "2":
            view_managers()

        elif choice == "3":
            update_manager()

        elif choice == "4":
            delete()

        elif choice == "5":
            break

        else:
            print("Invalid Choice")