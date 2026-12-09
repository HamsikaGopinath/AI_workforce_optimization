from model.skills import Skill


def add_skill():

    print("\n====== Add Skill ======\n")

    skill = {

        "employee_id": int(input("Employee ID : ")),

        "skill_name": input("Skill Name : "),

        "skill_level": int(input("Skill Level (1-10): "))

    }

    skill_id = Skill.add(skill)

    if skill_id:

        print("\nSkill Added Successfully")

    else:

        print("\nUnable to Add Skill")


def view_skills():

    skills = Skill.view_all()

    if not skills:

        print("\nNo Skills Found")

        return

    print("\n====== Employee Skills ======\n")

    for skill in skills:

        print(dict(skill))