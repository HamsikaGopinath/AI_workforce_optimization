"""
service/project_service.py
"""

import sqlite3
from model.project import Project
from model.manager import Manager
from model.project_skill import ProjectSkill


def add_project():
    print("\n========== ADD PROJECT ==========\n")

    try:
        project_name = input("Project Name : ").strip()
        client_name = input("Client Name : ").strip()

        if not project_name:
            print("\nError: Project Name is required.")
            return

        exp_input = input("Required Experience (Years) : ").strip()
        required_experience = int(exp_input) if exp_input.isdigit() else 0

        hours_input = input("Required Hours : ").strip()
        required_hours = int(hours_input) if hours_input.isdigit() else 0

        team_input = input("Team Size : ").strip()
        team_size = int(team_input) if team_input.isdigit() else 1

        budget_input = input("Budget : ").strip()
        budget = float(budget_input) if budget_input else 0.0

        mgr_id_input = input("Manager ID : ").strip()
        if not mgr_id_input.isdigit():
            print("\nError: Manager ID must be an integer.")
            return
        manager_id = int(mgr_id_input)

        if not Manager.search(manager_id):
            print(f"\nError: No Manager found with ID {manager_id}.")
            return

        start_date = input("Start Date (YYYY-MM-DD) : ").strip()
        deadline = input("Deadline (YYYY-MM-DD) : ").strip()
        priority = input("Priority (High/Medium/Low) : ").strip()

        project = {
            "project_name": project_name,
            "client_name": client_name,
            "required_experience": required_experience,
            "required_hours": required_hours,
            "team_size": team_size,
            "budget": budget,
            "manager_id": manager_id,
            "start_date": start_date,
            "deadline": deadline,
            "priority": priority
        }

        project_id = Project.add(project)

        if not project_id:
            print("\nUnable to add project.")
            return

        print(f"\nProject Created Successfully! (ID: {project_id})")

        # --- MULTI-SKILL & LEVEL ENTRY ---
        print("\n--- Enter Required Project Skills ---")
        print("(Leave skill name empty and press Enter when finished)\n")

        skill_count = 0
        while True:
            skill_name = input(f"Skill #{skill_count + 1} Name : ").strip()
            if not skill_name:
                break

            level_input = input(f"Required Level for '{skill_name}' (1-10) : ").strip()
            level = int(level_input) if level_input.isdigit() and 1 <= int(level_input) <= 10 else 5

            skill_data = {
                "project_id": project_id,
                "skill_name": skill_name,
                "required_level": level
            }

            ProjectSkill.add(skill_data)
            skill_count += 1

        print(f"\nProject setup complete. Added {skill_count} skill requirement(s).")

    except sqlite3.IntegrityError as e:
        if "FOREIGN KEY" in str(e).upper():
            print("\nError: Invalid Manager ID provided.")
        else:
            print(f"\nDatabase Error: {e}")
    except ValueError:
        print("\nInvalid input format. Please check numeric values.")


def view_projects():
    print("\n========== PROJECTS ==========\n")

    projects = Project.view_all()

    if not projects:
        print("No Projects Found.")
        return

    for proj in projects:
        # Convert sqlite3.Row or tuple to standard dict
        proj_dict = dict(proj) if not isinstance(proj, dict) else proj

        # Fetch skills safely
        skills = ProjectSkill.get_by_project(proj_dict["project_id"])

        formatted_skills = []
        if skills:
            for s in skills:
                # Convert skill row to dict if it isn't already
                skill_dict = dict(s) if hasattr(s, "keys") or isinstance(s, dict) else {}

                if skill_dict and "skill_name" in skill_dict and "required_level" in skill_dict:
                    formatted_skills.append(f"{skill_dict['skill_name']} (Lvl {skill_dict['required_level']})")
                elif isinstance(s, (tuple, list)) and len(s) >= 3:
                    # Fallback if returned as raw tuple (id, project_id, skill_name, required_level)
                    formatted_skills.append(f"{s[2]} (Lvl {s[3]})")

        proj_dict["skills"] = formatted_skills
        print(proj_dict)


def update_project():
    print("\n========== UPDATE PROJECT ==========\n")

    project_id_input = input("Project ID to Update : ").strip()

    if not project_id_input.isdigit():
        print("\nUpdate cancelled: Valid numeric Project ID is required.")
        return

    project_id = int(project_id_input)

    existing_proj = Project.search(project_id)
    if not existing_proj:
        print(f"\nNo project found with ID: {project_id}")
        return

    print("\nLeave blank to keep existing value.")

    new_name = input("New Project Name : ").strip()
    new_client = input("New Client Name : ").strip()
    new_exp = input("New Required Experience (Years) : ").strip()
    new_hours = input("New Required Hours : ").strip()
    new_team = input("New Team Size : ").strip()
    new_budget = input("New Budget : ").strip()
    new_mgr_id = input("New Manager ID : ").strip()
    new_start = input("New Start Date (YYYY-MM-DD) : ").strip()
    new_deadline = input("New Deadline (YYYY-MM-DD) : ").strip()
    new_priority = input("New Priority (High/Medium/Low) : ").strip()
    new_status = input("New Status (Ongoing/Completed/On Hold) : ").strip()

    update_data = {}

    if new_name:
        update_data["project_name"] = new_name
    if new_client:
        update_data["client_name"] = new_client
    if new_exp:
        update_data["required_experience"] = int(new_exp) if new_exp.isdigit() else 0
    if new_hours:
        update_data["required_hours"] = int(new_hours) if new_hours.isdigit() else 0
    if new_team:
        update_data["team_size"] = int(new_team) if new_team.isdigit() else 1
    if new_budget:
        try:
            update_data["budget"] = float(new_budget)
        except ValueError:
            print("\nError: Budget must be a valid number.")
            return

    if new_mgr_id:
        if not new_mgr_id.isdigit():
            print("\nError: Manager ID must be a number.")
            return
        if not Manager.search(int(new_mgr_id)):
            print(f"\nError: No Manager found with ID {new_mgr_id}.")
            return
        update_data["manager_id"] = int(new_mgr_id)

    if new_start:
        update_data["start_date"] = new_start
    if new_deadline:
        update_data["deadline"] = new_deadline
    if new_priority:
        update_data["priority"] = new_priority
    if new_status:
        update_data["status"] = new_status

    if not update_data:
        print("\nNo changes provided. Update cancelled.")
        return

    try:
        is_updated = Project.update(project_id, update_data)
        if is_updated:
            print("\nProject Updated Successfully.")
        else:
            print("\nFailed to update project.")
    except sqlite3.IntegrityError as e:
        print(f"\nDatabase Error: {e}")


def delete():
    print("\n========== DELETE PROJECT ==========\n")

    project_id_input = input("Project ID : ").strip()

    if not project_id_input.isdigit():
        print("\nDeletion cancelled: Valid numeric Project ID is required.")
        return

    project_id = int(project_id_input)

    try:
        is_deleted = Project.delete(project_id)

        if is_deleted:
            print(f"\nProject ID {project_id} Deleted Successfully.")
        else:
            print(f"\nFailed to delete: No project found with ID '{project_id}'.")

    except sqlite3.IntegrityError:
        print(
            f"\nCannot delete Project ID '{project_id}': Active resource allocations or timesheets reference this project.")
        print("Please remove linked records first.")