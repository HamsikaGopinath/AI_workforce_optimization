"""
model/report.py

Report Model
"""

from crud.create import insert_record
from crud.read import get_all, get_by_id
from constants import REPORT_TABLE


class Report:

    @staticmethod
    def add(report_data):
        return insert_record(REPORT_TABLE, report_data)

    @staticmethod
    def view_all():
        return get_all(REPORT_TABLE)

    @staticmethod
    def get_by_project(project_id):
        return get_by_id(REPORT_TABLE, "project_id", project_id)