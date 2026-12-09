"""
model/recommendation.py

Recommendation / AI Log Model
"""

from crud.create import insert_record
from crud.read import get_all, get_by_id
from constants import RECOMMENDATION_TABLE


class Recommendation:

    @staticmethod
    def add(data):
        return insert_record(RECOMMENDATION_TABLE, data)

    @staticmethod
    def view_all():
        return get_all(RECOMMENDATION_TABLE)

    @staticmethod
    def get_by_project(project_id):
        return get_by_id(RECOMMENDATION_TABLE, "project_id", project_id)