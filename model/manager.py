"""
model/manager.py
"""

from crud.create import insert_record
from crud.read import get_all, get_by_id
from crud.update import update_record
from crud.delete import delete_record

from constants import MANAGER_TABLE


class Manager:

    @staticmethod
    def add(data):
        return insert_record(MANAGER_TABLE, data)

    @staticmethod
    def view_all():
        return get_all(MANAGER_TABLE)

    @staticmethod
    def search(manager_id):
        return get_by_id(
            MANAGER_TABLE,
            "manager_id",
            manager_id
        )

    @staticmethod
    def update(manager_id, data):
        update_record(
            MANAGER_TABLE,
            "manager_id",
            manager_id,
            data
        )

    @staticmethod
    def delete(manager_id):
        delete_record(
            MANAGER_TABLE,
            "manager_id",
            manager_id,
        )