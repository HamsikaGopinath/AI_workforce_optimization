"""
service/workload_service.py
"""

from database.db_connection import get_connection

WEEKLY_CAPACITY = 40


def get_employee_workload(employee_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COALESCE(SUM(allocated_hours), 0)
        FROM allocations
        WHERE employee_id = ?
    """, (employee_id,))

    allocated_hours = cursor.fetchone()[0]

    conn.close()

    available_hours = WEEKLY_CAPACITY - allocated_hours

    utilization = (allocated_hours / WEEKLY_CAPACITY) * 100

    bench_hours = available_hours

    return {
        "capacity": WEEKLY_CAPACITY,
        "allocated": allocated_hours,
        "available": available_hours,
        "utilization": round(utilization, 2),
        "bench": bench_hours
    }

from model.employee import Employee


def show_all_workloads():

    employees = Employee.view_all()

    print("\n==============================")
    print("Employee Workload Summary")
    print("==============================")

    for employee in employees:

        workload = get_employee_workload(employee["employee_id"])

        print(f"""
Employee : {employee['employee_name']}
Capacity : {workload['capacity']}
Allocated : {workload['allocated']}
Available : {workload['available']}
Utilization : {workload['utilization']}%
Bench Hours : {workload['bench']}
""")