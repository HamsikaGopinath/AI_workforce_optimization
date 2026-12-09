from service.skill_service import *


def skill_menu():

    while True:

        print("\n====== Skill Management ======")

        print("1. Add Skill")
        print("2. View Skills")
        print("3. Back")

        choice = input("Enter Choice : ")

        if choice == "1":
            add_skill()

        elif choice == "2":
            view_skills()

        elif choice == "3":
            break

        else:
            print("Invalid Choice")