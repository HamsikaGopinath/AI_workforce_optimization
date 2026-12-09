"""
service/department_service.py
"""
"""
from model.department import Department


def add_department():

    print("\n========== ADD DEPARTMENT ==========\n")

    department = {

        "department_name": input("Department Name : "),

        "description": input("Description : ")

    }

    department_id = Department.add(department)

    print(f"\nDepartment Created Successfully.")

    print(f"Department ID : {department_id}")


def view_departments():

    print("\n========== DEPARTMENTS ==========\n")

    departments = Department.view_all()

    if not departments:
        print("No Departments Found.")
        return

    for department in departments:

        print(dict(department))

def delete():
    print("\n========== DELETE DEPARTMENT ==========\n")
    dep_id = input("Department ID : ").strip()

    if not dep_id:
        print("\nDeletion cancelled: Department ID cannot be empty.")
        return

    # Assuming Department.delete() returns True / 1 if deleted, or False / 0 / None if not found
    is_deleted = Department.delete(dep_id)

    if is_deleted:
        print("\nDepartment Deleted Successfully.")
    else:
        print(f"\nFailed to delete: No department found with ID '{dep_id}'.")
        
    """

"""
service/department_service.py
"""

from model.department import Department


def add_department():
    print("\n========== ADD DEPARTMENT ==========\n")

    department_name = input("Department Name : ").strip()
    description = input("Description : ").strip()

    if not department_name:
        print("\nError: Department Name cannot be empty.")
        return

    department = {
        "department_name": department_name,
        "description": description
    }

    department_id = Department.add(department)

    print(f"\nDepartment Created Successfully.")
    print(f"Department ID : {department_id}")


def view_departments():
    print("\n========== DEPARTMENTS ==========\n")

    departments = Department.view_all()

    if not departments:
        print("No Departments Found.")
        return

    for department in departments:
        print(dict(department))


def update_department():
    print("\n========== UPDATE DEPARTMENT ==========\n")

    dep_id = input("Department ID to Update : ").strip()

    if not dep_id:
        print("\nUpdate cancelled: Department ID cannot be empty.")
        return

    # Check if department exists first
    existing_dept = Department.search(dep_id)
    if not existing_dept:
        print(f"\nNo department found with ID: {dep_id}")
        return

    print(f"\nLeave blank to keep existing value.")
    new_name = input("New Department Name : ").strip()
    new_desc = input("New Description : ").strip()

    update_data = {}
    if new_name:
        update_data["department_name"] = new_name
    if new_desc:
        update_data["description"] = new_desc

    if not update_data:
        print("\nNo changes provided. Update cancelled.")
        return

    is_updated = Department.update(dep_id, update_data)

    if is_updated:
        print("\nDepartment Updated Successfully.")
    else:
        print("\nFailed to update department.")


def delete():
    print("\n========== DELETE DEPARTMENT ==========\n")

    dep_id = input("Department ID : ").strip()

    if not dep_id:
        print("\nDeletion cancelled: Department ID cannot be empty.")
        return

    is_deleted = Department.delete(dep_id)

    if is_deleted:
        print("\nDepartment Deleted Successfully.")
    else:
        print(f"\nFailed to delete: No department found with ID '{dep_id}'.")
