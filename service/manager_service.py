"""
service/manager_service.py
"""

from model.manager import Manager
import sqlite3
from model.department import Department

def add_manager():

    print("\n========== ADD MANAGER ==========\n")

    manager = {

        "manager_name": input("Manager Name : "),
        "email": input("Email : "),
        "phone": input("Phone : "),
        "department_id": int(input("Department ID : ")),
        "experience": int(input("Experience : ")),
        "salary": float(input("Salary : ")),
        "joining_date": input("Joining Date (YYYY-MM-DD): ")

    }

    manager_id = Manager.add(manager)

    if manager_id:
        print("\nManager Added Successfully!")
        print(f"Manager ID : {manager_id}")
    else:
        print("\nUnable to add manager.")


def view_managers():

    print("\n========== MANAGERS ==========\n")

    managers = Manager.view_all()

    if not managers:
        print("No Managers Found.")
        return

    for manager in managers:
        print(dict(manager))


def update_manager():
    print("\n========== UPDATE MANAGER ==========\n")

    manager_id = input("Manager ID to Update : ").strip()

    if not manager_id:
        print("\nUpdate cancelled: Manager ID cannot be empty.")
        return

    existing_manager = Manager.search(manager_id)
    if not existing_manager:
        print(f"\nNo Manager found with ID: {manager_id}")
        return

    print("\nLeave blank to keep existing value.")

    new_name = input("New Manager Name : ").strip()
    new_email = input("New Email : ").strip()
    new_phone = input("New Phone : ").strip()
    new_dept_id = input("New Department ID : ").strip()
    new_exp = input("New Experience : ").strip()
    new_salary = input("New Salary : ").strip()
    new_joining = input("New Joining Date (YYYY-MM-DD) : ").strip()

    update_data = {}
    if new_name:
        update_data["manager_name"] = new_name
    if new_email:
        update_data["email"] = new_email
    if new_phone:
        update_data["phone"] = new_phone

    if new_dept_id:
        if not new_dept_id.isdigit():
            print("\nError: Department ID must be a number.")
            return
        if not Department.search(int(new_dept_id)):
            print(f"\nError: No Department found with ID {new_dept_id}.")
            return
        update_data["department_id"] = int(new_dept_id)

    if new_exp:
        update_data["experience"] = int(new_exp) if new_exp.isdigit() else 0
    if new_salary:
        try:
            update_data["salary"] = float(new_salary)
        except ValueError:
            print("\nError: Salary must be a valid number.")
            return
    if new_joining:
        update_data["joining_date"] = new_joining

    if not update_data:
        print("\nNo changes provided. Update cancelled.")
        return

    try:
        is_updated = Manager.update(manager_id, update_data)
        if is_updated:
            print("\nManager Updated Successfully.")
        else:
            print("\nFailed to update manager.")
    except sqlite3.IntegrityError as e:
        if "UNIQUE" in str(e).upper():
            print("\nError: This email address is already in use by another manager.")
        else:
            print(f"\nDatabase Error: {e}")


def delete():
    print("\n========== DELETE MANAGER ==========\n")

    manager_id = input("Manager ID : ").strip()

    if not manager_id:
        print("\nDeletion cancelled: Manager ID cannot be empty.")
        return

    try:
        is_deleted = Manager.delete(manager_id)

        if is_deleted:
            print("\nManager Deleted Successfully.")
        else:
            print(f"\nFailed to delete: No manager found with ID '{manager_id}'.")

    except sqlite3.IntegrityError:
        print(
            f"\nCannot delete Manager ID '{manager_id}': Active projects, employees, or resources are assigned to this manager.")
        print("Please reassign or remove linked records before deleting.")