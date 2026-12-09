"""
model/project_skill.py

Project Skill Model
"""

from crud.create import insert_record
from crud.read import get_all, get_all_by_field
from crud.update import update_record
from crud.delete import delete_record

from constants import PROJECT_SKILL_TABLE


class ProjectSkill:

    @staticmethod
    def add(skill_data):
        return insert_record(PROJECT_SKILL_TABLE, skill_data)

    @staticmethod
    def view_all():
        return get_all(PROJECT_SKILL_TABLE)

    @staticmethod
    def get_by_project(project_id):
        return get_all_by_field(PROJECT_SKILL_TABLE, "project_id", int(project_id))

    @staticmethod
    def search(project_skill_id):
        return get_all_by_field(PROJECT_SKILL_TABLE, "project_skill_id", project_skill_id)

    @staticmethod
    def update(project_skill_id, skill_data):
        return update_record(
            PROJECT_SKILL_TABLE,
            "project_skill_id",
            project_skill_id,
            skill_data
        )

    @staticmethod
    def delete(project_skill_id):
        return delete_record(
            PROJECT_SKILL_TABLE,
            "project_skill_id",
            project_skill_id
        )