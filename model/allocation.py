from crud.create import insert_record
from crud.read import get_all, get_all_by_field
from constants import ALLOCATION_TABLE

from constants import ALLOCATION_TABLE


class Allocation:

    @staticmethod
    def add(data):
        return insert_record(ALLOCATION_TABLE, data)

    @staticmethod
    def view_all():
        return get_all(ALLOCATION_TABLE)

    @staticmethod
    def get_by_project(project_id):
        return get_all_by_field(ALLOCATION_TABLE, "project_id", int(project_id))