"""

from service.optimization_service import OptimizationService
from service.auto_allocation_service import AutoAllocationService

def optimization_menu():

    service = OptimizationService()

    while True:

        print("\n===================================")
        print(" AI Optimization Menu")
        print("===================================")

        print("1. Optimize Project")
        print("2. Optimize All Projects")
        print("3. Workload Balancing")
        print("4. Deadline Prediction")
        print("5. Hiring Recommendation")
        print("6. Automatic AI Allocation")
        print("7. Back")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            service.optimize_project()

        elif choice == "2":
            service.optimize_all()

        elif choice == "3":
            service.balance_workload()

        elif choice == "4":
            service.predict_deadlines()

        elif choice == "5":
            service.hiring_analysis()


        elif choice == "6":

            AutoAllocationService().allocate()


        elif choice == "7":

            break

        else:
            print("Invalid Choice")

            """

from service.optimization_service import run_workload_optimization


def optimization_menu():
    while True:
        print("\n====== AI Optimization ======")
        print("1. Run Workforce Workload Optimization Engine")
        print("2. Back")

        choice = input("\nEnter Choice : ").strip()

        if choice == "1":
            run_workload_optimization()
        elif choice == "2":
            break
        else:
            print("\nInvalid Choice!")