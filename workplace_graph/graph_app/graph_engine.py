import networkx as nx
import lancedb
import pandas as pd

# ----------------------------------
# LanceDB Connection
# ----------------------------------
DB_PATH = "C:/Users/kshit/OneDrive/Desktop/workplace_graph_project/lancedb"
db = lancedb.connect(DB_PATH)

_GRAPH = None

# ----------------------------------
# Safe table reader
# ----------------------------------
def _read_table(table_name, required=True):
    try:
        df = db.open_table(table_name).to_pandas()
        if df.empty and required:
            raise RuntimeError(f"Table '{table_name}' is empty")
        return df
    except Exception as e:
        if required:
            raise RuntimeError(f"LanceDB table '{table_name}' error: {e}")
        return pd.DataFrame()

# ----------------------------------
# Main Graph Builder
# ----------------------------------
def get_graph(force_rebuild=False):
    """
    ORGANIZATIONAL WORKFLOW GRAPH

    Organization
        ↓
    Team
        ↓
    Employee (with role in label)
        ↓
    Task
        ↓
    Module
        ↓
    Project
        ↓
    System (optional)
    """

    global _GRAPH
    if _GRAPH is not None and not force_rebuild:
        return _GRAPH

    G = nx.DiGraph()

    # -------------------------
    # LOAD TABLES
    # -------------------------
    organizations = _read_table("organizations", required=False)
    teams = _read_table("teams", required=False)
    employees = _read_table("employees", required=False)
    projects = _read_table("projects", required=False)
    modules = _read_table("modules", required=False)
    tasks = _read_table("tasks", required=False)
    systems = _read_table("systems", required=False)
    project_systems = _read_table("project_systems", required=False)

    # -------------------------
    # ORGANIZATIONS
    # -------------------------
    for _, org in organizations.iterrows():
        org_node = f"ORG_{org['id']}"
        G.add_node(
            org_node,
            label=org.get("name", f"Organization {org['id']}"),
            type="organization"
        )

    # -------------------------
    # TEAMS → ORGANIZATIONS
    # -------------------------
    for _, t in teams.iterrows():
        team_node = f"TEAM_{t['id']}"
        G.add_node(
            team_node,
            label=t.get("name", f"Team {t['id']}"),
            type="team"
        )
        org_id = t.get("organization_id")
        if pd.notna(org_id):
            org_node = f"ORG_{org_id}"
            if org_node in G:
                G.add_edge(org_node, team_node, relation="HAS_TEAM")

    # -------------------------
    # EMPLOYEES → TEAMS & Reporting → Roles in label
    # -------------------------
    for _, e in employees.iterrows():
        emp_node = f"EMP_{e['employee_id']}"
        role = e.get("role", "Employee")
        G.add_node(
            emp_node,
            label=f"{e.get('name')} ({role})",
            type="employee",
            role=role
        )

        # Employee → Team
        team_id = e.get("team_id")
        if pd.notna(team_id):
            team_node = f"TEAM_{team_id}"
            if team_node in G:
                G.add_edge(emp_node, team_node, relation="WORKS_IN")

        # Reporting hierarchy (employee → manager)
        if "manager_id" in e and pd.notna(e["manager_id"]):
            mgr_node = f"EMP_{int(e['manager_id'])}"
            if mgr_node in G:
                G.add_edge(emp_node, mgr_node, relation="REPORTS_TO")

    # -------------------------
    # PROJECTS
    # -------------------------
    for _, p in projects.iterrows():
        proj_node = f"PROJ_{p['project_id']}"
        G.add_node(
            proj_node,
            label=p.get("project_name", f"Project {p['project_id']}"),
            type="project"
        )

    # -------------------------
    # MODULES → PROJECTS
    # -------------------------
    for _, m in modules.iterrows():
        mod_node = f"MOD_{m['module_id']}"
        proj_node = f"PROJ_{m['project_id']}"
        G.add_node(
            mod_node,
            label=m.get("module_name", f"Module {m['module_id']}"),
            type="module"
        )
        if proj_node in G:
            G.add_edge(mod_node, proj_node, relation="DELIVERS")

    # -------------------------
    # TASKS → MODULES & Employee assignment
    # -------------------------
    for _, t in tasks.iterrows():
        task_node = f"TASK_{t['task_id']}"
        mod_node = f"MOD_{t['module_id']}"
        G.add_node(
            task_node,
            label=t.get("task_name", f"Task {t['task_id']}"),
            type="task",
            status=t.get("status", "unknown")
        )

        if mod_node in G:
            G.add_edge(task_node, mod_node, relation="PART_OF")

        # Task dependencies
        if "depends_on_task_id" in t and pd.notna(t["depends_on_task_id"]):
            dep_node = f"TASK_{int(t['depends_on_task_id'])}"
            if dep_node in G:
                G.add_edge(task_node, dep_node, relation="DEPENDS_ON")

        # Employee → Task assignment
        if "assignee_id" in t and pd.notna(t["assignee_id"]):
            emp_node = f"EMP_{int(t['assignee_id'])}"
            if emp_node in G:
                G.add_edge(emp_node, task_node, relation="WORKS_ON")

    # -------------------------
    # SYSTEM NODES
    # -------------------------
    for _, s in systems.iterrows():
        sys_node = f"SYSTEM_{s['id']}"
        G.add_node(
            sys_node,
            label=s.get("name", f"System {s['id']}"),
            type="system"
        )

    # -------------------------
    # PROJECT → SYSTEM relationships
    # -------------------------
    for _, ps in project_systems.iterrows():
        proj_node = f"PROJ_{ps['project_id']}"
        sys_node = f"SYSTEM_{ps['system_id']}"
        if proj_node in G and sys_node in G:
            G.add_edge(proj_node, sys_node, relation=ps.get("relation", "USES"))

    _GRAPH = G
    return G

# ----------------------------------
# Debug helper
# ----------------------------------
def summarize_graph(G):
    print("Total Nodes:", G.number_of_nodes())
    print("Total Edges:", G.number_of_edges())
    node_types = pd.Series([d.get("type", "unknown") for _, d in G.nodes(data=True)]).value_counts()
    print("Node Types:", node_types.to_dict())


