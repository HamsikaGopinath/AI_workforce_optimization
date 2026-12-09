"""
model/timesheet.py

Timesheet Model
"""

from crud.create import insert_record
from crud.read import get_all, get_by_id
from crud.delete import delete_record
from constants import TIMESHEET_TABLE


class Timesheet:

    @staticmethod
    def add(timesheet_data):
        return insert_record(TIMESHEET_TABLE, timesheet_data)

    @staticmethod
    def view_all():
        return get_all(TIMESHEET_TABLE)

    @staticmethod
    def get_by_employee(employee_id):
        return get_by_id(TIMESHEET_TABLE, "employee_id", employee_id)

    @staticmethod
    def get_by_project(project_id):
        return get_by_id(TIMESHEET_TABLE, "project_id", project_id)

    @staticmethod
    def delete(timesheet_id):
        return delete_record(TIMESHEET_TABLE, "timesheet_id", timesheet_id)