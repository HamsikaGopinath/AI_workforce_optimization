from service.project_skill_service import (
    add_project_skill,
    view_project_skills,
    update_project_skill,
    delete_project_skill
)


def project_skill_menu():

    while True:

        print("\n====== Project Skill Requirements Management ======")

        print("1. Add Skill to Project")
        print("2. View Project Skills")
        print("3. Update Project Skill Level")
        print("4. Delete Project Skill")
        print("5. Back")

        choice = input("\nEnter Choice : ").strip()

        if choice == "1":
            add_project_skill()

        elif choice == "2":
            view_project_skills()

        elif choice == "3":
            update_project_skill()

        elif choice == "4":
            delete_project_skill()

        elif choice == "5":
            break

        else:
            print("\nInvalid Choice! Please try again.")