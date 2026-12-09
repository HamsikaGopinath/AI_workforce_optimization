from crud.create import insert_record
from crud.read import get_all

department = {
    "department_name": "Development",
    "description": "Software Development"
}

insert_record(
    "departments",
    department
)

rows = get_all("departments")

for row in rows:
    print(dict(row))