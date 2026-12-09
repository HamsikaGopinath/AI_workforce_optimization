"""
model/department.py

Department Model
"""

from crud.create import insert_record
from crud.read import get_all, get_by_id
from crud.update import update_record
from crud.delete import delete_record

from constants import DEPARTMENT_TABLE
"""

class Department:

    @staticmethod
    def add(data):
        return insert_record(DEPARTMENT_TABLE, data)

    @staticmethod
    def view_all():
        return get_all(DEPARTMENT_TABLE)

    @staticmethod
    def search(department_id):
        return get_by_id(
            DEPARTMENT_TABLE,
            "department_id",
            department_id
        )

    @staticmethod
    def update(department_id, data):
        update_record(
            DEPARTMENT_TABLE,
            "department_id",
            department_id,
            data
        )

    @staticmethod
    def delete(department_id):
        delete_record(
            DEPARTMENT_TABLE,
            "department_id",
            department_id
        )
        
"""

"""
model/department.py

Department Model
"""

from crud.create import insert_record
from crud.read import get_all, get_by_id
from crud.update import update_record
from crud.delete import delete_record

from constants import DEPARTMENT_TABLE


class Department:

    @staticmethod
    def add(data):
        return insert_record(DEPARTMENT_TABLE, data)

    @staticmethod
    def view_all():
        return get_all(DEPARTMENT_TABLE)

    @staticmethod
    def search(department_id):
        return get_by_id(
            DEPARTMENT_TABLE,
            "department_id",
            department_id
        )

    @staticmethod
    def update(department_id, data):
        # Return result (e.g., boolean or rowcount) so the service knows if it succeeded
        return update_record(
            DEPARTMENT_TABLE,
            "department_id",
            department_id,
            data
        )

    @staticmethod
    def delete(department_id):
        # Added 'return' here so service receives True/False or deleted row count
        return delete_record(
            DEPARTMENT_TABLE,
            "department_id",
            department_id
        )