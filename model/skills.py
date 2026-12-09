from crud.create import insert_record
from crud.read import get_all
from crud.update import update_record
from crud.delete import delete_record

from constants import SKILL_TABLE


class Skill:

    @staticmethod
    def add(data):
        return insert_record(SKILL_TABLE, data)

    @staticmethod
    def view_all():
        return get_all(SKILL_TABLE)

    @staticmethod
    def update(skill_id, data):
        update_record(
            SKILL_TABLE,
            "skill_id",
            skill_id,
            data
        )

    @staticmethod
    def delete(skill_id):
        delete_record(
            SKILL_TABLE,
            "skill_id",
            skill_id
        )