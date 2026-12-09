"""
service/project_skill_service.py
"""

import sqlite3
from model.project_skill import ProjectSkill
from model.project import Project


def add_project_skill():

    print("\n========== ADD PROJECT SKILL ==========\n")

    proj_id_input = input("Project ID : ").strip()
    if not proj_id_input.isdigit():
        print("\nError: Project ID must be a number.")
        return

    project_id = int(proj_id_input)
    if not Project.search(project_id):
        print(f"\nError: No Project found with ID {project_id}.")
        return

    skill_name = input("Skill Name : ").strip()
    if not skill_name:
        print("\nError: Skill Name cannot be empty.")
        return

    level_input = input("Required Level (1-10) : ").strip()
    if not level_input.isdigit() or not (1 <= int(level_input) <= 10):
        print("\nError: Required Level must be an integer between 1 and 10.")
        return

    skill_data = {
        "project_id": project_id,
        "skill_name": skill_name,
        "required_level": int(level_input)
    }

    try:
        skill_id = ProjectSkill.add(skill_data)
        if skill_id:
            print("\nProject Skill Added Successfully!")
            print(f"Project Skill ID : {skill_id}")
        else:
            print("\nUnable to add project skill.")
    except sqlite3.IntegrityError as e:
        print(f"\nDatabase Error: {e}")


def view_project_skills():

    print("\n========== PROJECT SKILLS ==========\n")

    proj_id_input = input("Project ID (leave blank to view all) : ").strip()

    if proj_id_input:
        if not proj_id_input.isdigit():
            print("\nError: Project ID must be a number.")
            return
        skills = ProjectSkill.get_by_project(int(proj_id_input))
    else:
        skills = ProjectSkill.view_all()

    if not skills:
        print("No Project Skills Found.")
        return

    for skill in skills:
        print(dict(skill))


def update_project_skill():

    print("\n========== UPDATE PROJECT SKILL ==========\n")

    skill_id_input = input("Project Skill ID to Update : ").strip()
    if not skill_id_input.isdigit():
        print("\nUpdate cancelled: Valid Project Skill ID is required.")
        return

    ps_id = int(skill_id_input)
    existing_skill = ProjectSkill.search(ps_id)
    if not existing_skill:
        print(f"\nNo Project Skill found with ID: {ps_id}")
        return

    print("\nLeave blank to keep existing value.")
    new_skill_name = input("New Skill Name : ").strip()
    new_level = input("New Required Level (1-10) : ").strip()

    update_data = {}

    if new_skill_name:
        update_data["skill_name"] = new_skill_name

    if new_level:
        if not new_level.isdigit() or not (1 <= int(new_level) <= 10):
            print("\nError: Level must be an integer between 1 and 10.")
            return
        update_data["required_level"] = int(new_level)

    if not update_data:
        print("\nNo changes provided. Update cancelled.")
        return

    is_updated = ProjectSkill.update(ps_id, update_data)
    if is_updated:
        print("\nProject Skill Updated Successfully.")
    else:
        print("\nFailed to update project skill.")


def delete_project_skill():

    print("\n========== DELETE PROJECT SKILL ==========\n")

    skill_id_input = input("Project Skill ID : ").strip()
    if not skill_id_input.isdigit():
        print("\nDeletion cancelled: Valid Project Skill ID is required.")
        return

    ps_id = int(skill_id_input)
    is_deleted = ProjectSkill.delete(ps_id)

    if is_deleted:
        print("\nProject Skill Deleted Successfully.")
    else:
        print(f"\nFailed to delete: No project skill found with ID '{ps_id}'.")