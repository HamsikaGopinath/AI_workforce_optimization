"""

from service.allocation_service import *
from service.workload_service import show_all_workloads
from service.recommendation_service import show_recommendation


def allocation_menu():

    while True:

        print("\n====== Resource Allocation ======")

        print("1. Allocate Employee")
        print("2. View Allocations")
        print("3. View Employee Workload")
        print("3. Recommend Employee")
        print("5. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            allocate_employee()

        elif choice == "2":
            view_allocations()

        elif choice == "3":
            show_all_workloads()

        elif choice == "4":
            show_recommendation()

        elif choice == "5":
            break

        else:
            print("Invalid Choice")

"""

"""
menus/allocation_menu.py
"""

from service.allocation_service import run_auto_allocation
from model.allocation import Allocation


def allocation_menu():

    while True:

        print("\n====== Resource Allocation Engine (AI / ML) ======")
        print("1. Run Automatic ML Allocation for a Project")
        print("2. View All Allocations")
        print("3. Back")

        choice = input("\nEnter Choice : ").strip()

        if choice == "1":
            proj_id_input = input("Enter Project ID for Auto-Allocation : ").strip()
            if proj_id_input.isdigit():
                run_auto_allocation(int(proj_id_input))
            else:
                print("Invalid Project ID. Please enter a valid integer.")

        elif choice == "2":
            allocations = Allocation.view_all()
            if not allocations:
                print("\nNo allocations found.")
            else:
                print("\n========== ALLOCATIONS ==========")
                for alloc in allocations:
                    print(dict(alloc))

        elif choice == "3":
            break

        else:
            print("\nInvalid choice. Please try again.")