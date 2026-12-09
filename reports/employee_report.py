from model.employee import Employee


def generate_employee_report():

    employees = Employee.view_all()

    print("\n" + "=" * 90)
    print("                     EMPLOYEE REPORT")
    print("=" * 90)

    print(
        f"{'ID':<5}"
        f"{'Name':<20}"
        f"{'Designation':<20}"
        f"{'Experience':<12}"
        f"{'Performance':<12}"
    )

    print("-" * 90)

    for emp in employees:

        print(
            f"{emp['employee_id']:<5}"
            f"{emp['employee_name']:<20}"
            f"{emp['designation']:<20}"
            f"{emp['experience']:<12}"
            f"{emp['performance_score']:<12}"
        )

    print("=" * 90)