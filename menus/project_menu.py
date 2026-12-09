from service.project_service import *


def project_menu():

    while True:

        print("\n====== Project Management ======")

        print("1. Add Project")
        print("2. View Projects")
        print("3. Update Project")
        print("4. Delete Project")
        print("5. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            add_project()

        elif choice == "2":
            view_projects()

        elif choice == "3":
             update_project()

        elif choice == "4":
            delete()
            
        elif choice == "5":
            break

        else:
            print("Invalid Choice")