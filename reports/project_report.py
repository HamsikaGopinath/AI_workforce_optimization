from model.project import Project


def generate_project_report():

    projects = Project.view_all()

    print("\n" + "=" * 90)
    print("                     PROJECT REPORT")
    print("=" * 90)

    for project in projects:

        print(f"Project ID     : {project['project_id']}")
        print(f"Project Name   : {project['project_name']}")
        print(f"Client         : {project['client_name']}")
        print(f"Required Hours : {project['required_hours']}")
        print(f"Priority       : {project['priority']}")
        print("-" * 90)