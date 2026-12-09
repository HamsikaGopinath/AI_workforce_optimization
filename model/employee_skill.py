"""
model/employee_skill.py
"""

from crud.read import get_by_id
from constants import EMPLOYEE_SKILL_TABLE


class EmployeeSkill:

    @staticmethod
    def get_by_employee(employee_id):
        return get_by_id(EMPLOYEE_SKILL_TABLE, "employee_id", employee_id)