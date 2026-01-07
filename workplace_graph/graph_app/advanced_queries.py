import networkx as nx
from graph_app.graph_engine import get_graph


def _get_node_by_label(G, label):
    for node, data in G.nodes(data=True):
        if data.get("label") == label:
            return node
    return None


def full_reporting_chain(employee_name):
    G = get_graph()

    emp_id = _get_node_by_label(G, employee_name)

    if emp_id is None:
        return []

    chain = []
    current = emp_id

    while True:
        managers = [
            u for u, v, d in G.in_edges(current, data=True)
            if d.get("relation") == "REPORTS_TO"
        ]
        if not managers:
            break

        manager = managers[0]
        chain.append(G.nodes[manager]["label"])
        current = manager

    return chain


def impact_analysis(employee_name):
    G = get_graph()
    emp_id = _get_node_by_label(G, employee_name)

    if emp_id is None:
        return []

    impacted = set()

    for _, target, d in G.out_edges(emp_id, data=True):
        if d.get("relation") in ("WORKS_ON", "MANAGES"):
            impacted.add(G.nodes[target]["label"])

    return list(impacted)


def critical_employees(top_n=3):
    G = get_graph()

    employee_nodes = [
        n for n, d in G.nodes(data=True)
        if d.get("type") == "employee"
    ]

    scores = nx.degree_centrality(G)

    ranked = sorted(
        [(G.nodes[n]["label"], scores[n]) for n in employee_nodes],
        key=lambda x: x[1],
        reverse=True
    )

    return ranked[:top_n]


def team_workload(team_name):
    G = get_graph()

    # Find team node by label
    team_id = None
    for n, d in G.nodes(data=True):
        if d.get("label") == team_name and d.get("type") == "team":
            team_id = n
            break

    if team_id is None:
        return {}

    # Employees who WORK_IN the team
    members = [
        u for u, v, d in G.in_edges(team_id, data=True)
        if d.get("relation") == "WORKS_IN"
    ]

    member_names = [G.nodes[m]["label"] for m in members]

    # Count dependencies (projects, reports, etc.)
    total_dependencies = sum(G.out_degree(m) for m in members)

    return {
        "team": team_name,
        "members": member_names,
        "total_dependencies": total_dependencies
    }




def single_point_of_failure(min_connections=2):
    G = get_graph()
    critical = []

    for node, data in G.nodes(data=True):
        if data.get("type") == "employee" and G.degree(node) > min_connections:
            critical.append(data["label"])

    return critical

