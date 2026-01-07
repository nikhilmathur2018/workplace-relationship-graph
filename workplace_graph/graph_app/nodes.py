import pandas as pd
from .lancedb_client import get_db


def create_employee_nodes():
    db = get_db()

    employees = pd.DataFrame([
        {
            "id": "E1",
            "type": "Employee",
            "name": "Rahul",
            "designation": "Software Engineer",
            "department": "Backend"
        },
        {
            "id": "E2",
            "type": "Employee",
            "name": "Ananya",
            "designation": "Engineering Manager",
            "department": "Backend"
        },
        {
            "id": "E3",
            "type": "Employee",
            "name": "Karan",
            "designation": "Frontend Engineer",
            "department": "Frontend"
        }
    ])

    db.create_table("employees", employees, mode="overwrite")
    print("Employee nodes created")


def create_team_nodes():
    db = get_db()

    teams = pd.DataFrame([
        {
            "id": "T1",
            "type": "Team",
            "name": "Backend Team"
        },
        {
            "id": "T2",
            "type": "Team",
            "name": "Frontend Team"
        }
    ])

    db.create_table("teams", teams, mode="overwrite")
    print("Team nodes created")


def create_project_nodes():
    db = get_db()

    projects = pd.DataFrame([
        {
            "id": "P1",
            "type": "Project",
            "name": "Billing System",
            "status": "Active"
        },
        {
            "id": "P2",
            "type": "Project",
            "name": "UI Revamp",
            "status": "Planning"
        }
    ])

    db.create_table("projects", projects, mode="overwrite")
    print("Project nodes created")


def create_organization_nodes():
    db = get_db()

    organizations = pd.DataFrame([
        {
            "id": "O1",
            "type": "Organization",
            "name": "TechCorp"
        }
    ])

    db.create_table("organizations", organizations, mode="overwrite")
    print("Organization nodes created")



