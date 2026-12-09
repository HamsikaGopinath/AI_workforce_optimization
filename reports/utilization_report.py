from service.analytics_service import get_employee_utilization


def generate_utilization_report():

    employees = get_employee_utilization()

    print("\n" + "=" * 90)
    print("                  EMPLOYEE UTILIZATION REPORT")
    print("=" * 90)

    print(
        f"{'Employee':<20}"
        f"{'Allocated':<12}"
        f"{'Available':<12}"
        f"{'Utilization':<15}"
    )

    print("-" * 90)

    for emp in employees:

        print(
            f"{emp['employee_name']:<20}"
            f"{emp['allocated']:<12}"
            f"{emp['available']:<12}"
            f"{emp['utilization']:<15}%"
        )

    print("=" * 90)