import lancedb

db = lancedb.connect("lancedb_data")

# ---------- Teams ----------
db.create_table(
    "teams",
    data=[
        {"id": 1, "name": "Engineering"},
        {"id": 2, "name": "Operations"},
    ],
    mode="overwrite"
)

# ---------- Employees ----------
db.create_table(
    "employees",
    data=[
        {"id": 1, "name": "Alice", "team_id": 1},
        {"id": 2, "name": "Bob", "team_id": 1},
        {"id": 3, "name": "Charlie", "team_id": 2},
    ],
    mode="overwrite"
)

# ---------- Projects ----------
db.create_table(
    "projects",
    data=[
        {"id": 1, "name": "Graph Platform"},
        {"id": 2, "name": "Monitoring System"},
    ],
    mode="overwrite"
)

# ---------- Project Assignments ----------
db.create_table(
    "project_assignments",
    data=[
        {"employee_id": 1, "project_id": 1},
        {"employee_id": 2, "project_id": 1},
        {"employee_id": 3, "project_id": 2},
    ],
    mode="overwrite"
)

print("✅ LanceDB seeded successfully")



