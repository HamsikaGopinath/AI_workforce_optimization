from service.analytics_service import *


def analytics_menu():

    while True:

        print("\n====== Analytics ======")

        print("1 Employee Utilization")

        print("2 Overloaded Employees")

        print("3 High Utilization")

        print("4 Under Utilization")

        print("5 Bench Employees")

        print("6 Department Summary")

        print("7 Back")

        choice = input("\nChoice : ")

        if choice == "1":

            for employee in get_employee_utilization():

                print(employee)

        elif choice == "2":

            print(get_overloaded_employees())

        elif choice == "3":

            print(get_high_utilization())

        elif choice == "4":

            print(get_underutilized())

        elif choice == "5":

            print(get_bench_employees())

        elif choice == "6":

            print(get_department_summary())

        elif choice == "7":

            break