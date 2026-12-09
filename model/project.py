from crud.create import insert_record
from crud.read import get_all, get_by_id
from crud.update import update_record
from crud.delete import delete_record

from constants import PROJECT_TABLE


class Project:

    @staticmethod
    def add(data):
        return insert_record(PROJECT_TABLE, data)

    @staticmethod
    def view_all():
        return get_all(PROJECT_TABLE)

    @staticmethod
    def search(project_id):
        return get_by_id(PROJECT_TABLE, "project_id", int(project_id))

    @staticmethod
    def update(project_id, data):
        return update_record(PROJECT_TABLE, "project_id", int(project_id), data)

    @staticmethod
    def delete(project_id):
        return delete_record(PROJECT_TABLE, "project_id", int(project_id))