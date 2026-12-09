"""
service/employee_service.py
"""
"""
from model.employee import Employee


def add_employee():

    print("\n===== ADD EMPLOYEE =====")

    employee = {

        "employee_name": input("Name : "),

        "email": input("Email : "),

        "phone": input("Phone : "),

        "designation": input("Designation : "),

        "department_id": int(input("Department ID : ")),

        "manager_id": int(input("Manager ID : ")),

        "experience": int(input("Experience : ")),

        "salary": float(input("Salary : ")),

        "joining_date": input("Joining Date (YYYY-MM-DD): ")

    }

    employee_id = Employee.add(employee)

    print(f"\nEmployee Added Successfully.")

    try:
        employee_id = int(input("Employee ID: "))
    except ValueError:
        print("Please enter a valid integer.")


def view_employees():

    print("\n===== EMPLOYEE LIST =====")

    employees = Employee.view_all()

    for employee in employees:

        print(dict(employee))
        
"""

"""
service/employee_service.py
"""

import json
import sqlite3
from model.employee import Employee
from model.department import Department
from model.manager import Manager


def parse_skills_input(raw_skills: str, as_json: bool = False):
    """
    Parses comma-separated input into a clean string or JSON array.
    Example input: " Python, Machine Learning , SQL "
    Returns: "Python, Machine Learning, SQL" OR '["Python", "Machine Learning", "SQL"]'
    """
    if not raw_skills:
        return "" if not as_json else "[]"

    # Split by comma, strip whitespace, and drop empty tokens
    skills_list = [s.strip() for s in raw_skills.split(",") if s.strip()]

    if as_json:
        return json.dumps(skills_list)
    return ", ".join(skills_list)


def add_employee():

    print("\n===== ADD EMPLOYEE =====")

    try:
        employee_name = input("Name : ").strip()
        email = input("Email : ").strip()
        phone = input("Phone : ").strip()
        designation = input("Designation : ").strip()

        if not employee_name:
            print("\nError: Employee Name is required.")
            return

        dept_id_input = input("Department ID : ").strip()
        if not dept_id_input.isdigit():
            print("\nError: Department ID must be an integer.")
            return
        department_id = int(dept_id_input)

        if not Department.search(department_id):
            print(f"\nError: No Department found with ID {department_id}.")
            return

        mgr_id_input = input("Manager ID : ").strip()
        if not mgr_id_input.isdigit():
            print("\nError: Manager ID must be an integer.")
            return
        manager_id = int(mgr_id_input)

        if not Manager.search(manager_id):
            print(f"\nError: No Manager found with ID {manager_id}.")
            return

        exp_input = input("Experience (years) : ").strip()
        experience = int(exp_input) if exp_input.isdigit() else 0

        # Prompt for multiple skills (comma-separated)
        raw_skills = input("Skills (comma-separated, e.g. Python, ML, SQL) : ").strip()
        skills = parse_skills_input(raw_skills)

        sal_input = input("Salary : ").strip()
        salary = float(sal_input) if sal_input else 0.0

        joining_date = input("Joining Date (YYYY-MM-DD): ").strip()

        employee = {
            "employee_name": employee_name,
            "email": email,
            "phone": phone,
            "designation": designation,
            "department_id": department_id,
            "manager_id": manager_id,
            "experience": experience,
            "skills": skills,
            "salary": salary,
            "joining_date": joining_date
        }

        employee_id = Employee.add(employee)

        if employee_id:
            print(f"\nEmployee Added Successfully.")
            print(f"Employee ID : {employee_id}")
        else:
            print("\nUnable to add employee.")

    except sqlite3.IntegrityError as e:
        if "UNIQUE" in str(e).upper():
            print("\nError: An employee with this Email already exists.")
        elif "FOREIGN KEY" in str(e).upper():
            print("\nError: Invalid Department ID or Manager ID provided.")
        else:
            print(f"\nDatabase Error: {e}")
    except ValueError:
        print("\nInvalid input format. Please check numeric values.")


def view_employees():

    print("\n===== EMPLOYEE LIST =====")

    employees = Employee.view_all()

    if not employees:
        print("No Employees Found.")
        return

    for employee in employees:
        print(dict(employee))


def update_employee():

    print("\n===== UPDATE EMPLOYEE =====")

    emp_id = input("Employee ID to Update : ").strip()

    if not emp_id:
        print("\nUpdate cancelled: Employee ID cannot be empty.")
        return

    existing_emp = Employee.search(emp_id)
    if not existing_emp:
        print(f"\nNo employee found with ID: {emp_id}")
        return

    print("\nLeave blank to keep existing value.")

    new_name = input("New Name : ").strip()
    new_email = input("New Email : ").strip()
    new_phone = input("New Phone : ").strip()
    new_designation = input("New Designation : ").strip()
    new_dept_id = input("New Department ID : ").strip()
    new_mgr_id = input("New Manager ID : ").strip()
    new_exp = input("New Experience : ").strip()
    new_skills = input("New Skills (comma-separated) : ").strip()
    new_salary = input("New Salary : ").strip()
    new_status = input("New Status (Active/Inactive) : ").strip()

    update_data = {}

    if new_name:
        update_data["employee_name"] = new_name
    if new_email:
        update_data["email"] = new_email
    if new_phone:
        update_data["phone"] = new_phone
    if new_designation:
        update_data["designation"] = new_designation

    if new_dept_id:
        if not new_dept_id.isdigit():
            print("\nError: Department ID must be a number.")
            return
        if not Department.search(int(new_dept_id)):
            print(f"\nError: No Department found with ID {new_dept_id}.")
            return
        update_data["department_id"] = int(new_dept_id)

    if new_mgr_id:
        if not new_mgr_id.isdigit():
            print("\nError: Manager ID must be a number.")
            return
        if not Manager.search(int(new_mgr_id)):
            print(f"\nError: No Manager found with ID {new_mgr_id}.")
            return
        update_data["manager_id"] = int(new_mgr_id)

    if new_exp:
        update_data["experience"] = int(new_exp) if new_exp.isdigit() else 0

    if new_skills:
        update_data["skills"] = parse_skills_input(new_skills)

    if new_salary:
        try:
            update_data["salary"] = float(new_salary)
        except ValueError:
            print("\nError: Salary must be a valid number.")
            return

    if new_status:
        update_data["status"] = new_status

    if not update_data:
        print("\nNo changes provided. Update cancelled.")
        return

    try:
        is_updated = Employee.update(emp_id, update_data)
        if is_updated:
            print("\nEmployee Updated Successfully.")
        else:
            print("\nFailed to update employee.")
    except sqlite3.IntegrityError as e:
        if "UNIQUE" in str(e).upper():
            print("\nError: This email address is already in use by another employee.")
        else:
            print(f"\nDatabase Error: {e}")


def delete():

    print("\n===== DELETE EMPLOYEE =====")

    emp_id = input("Employee ID : ").strip()

    if not emp_id:
        print("\nDeletion cancelled: Employee ID cannot be empty.")
        return

    try:
        is_deleted = Employee.delete(emp_id)

        if is_deleted:
            print("\nEmployee Deleted Successfully.")
        else:
            print(f"\nFailed to delete: No employee found with ID '{emp_id}'.")

    except sqlite3.IntegrityError:
        print(f"\nCannot delete Employee ID '{emp_id}': Active project assignments or timesheets reference this employee.")
        print("Please remove linked records first.")