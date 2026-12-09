"""
model/employee.py

Employee Model
"""

from crud.create import insert_record
from crud.read import get_all, get_by_id
from crud.update import update_record
from crud.delete import delete_record

from constants import EMPLOYEE_TABLE


class Employee:

    @staticmethod
    def add(employee_data):
        """
        Add new employee.
        """
        return insert_record(
            EMPLOYEE_TABLE,
            employee_data
        )

    @staticmethod
    def view_all():
        """
        View all employees.
        """
        return get_all(
            EMPLOYEE_TABLE
        )

    @staticmethod
    def search(employee_id):
        """
        Search employee.
        """
        return get_by_id(
            EMPLOYEE_TABLE,
            "employee_id",
            employee_id
        )

    @staticmethod
    def update(employee_id, employee_data):
        """
        Update employee.
        """
        update_record(
            EMPLOYEE_TABLE,
            "employee_id",
            employee_id,
            employee_data
        )

    @staticmethod
    def delete(employee_id):
        """
        Delete employee.
        """
        delete_record(
            EMPLOYEE_TABLE,
            "employee_id",
            employee_id
        )