import networkx as nx
import matplotlib.pyplot as plt

from .lancedb_client import get_db


def visualize_workplace_graph():
    db = get_db()

    employees = db.open_table("employees").to_pandas()
    teams = db.open_table("teams").to_pandas()
    projects = db.open_table("projects").to_pandas()
    relationships = db.open_table("relationships").to_pandas()

    G = nx.DiGraph()

    node_colors = []

    for _, row in employees.iterrows():
        G.add_node(row["id"], label=row["name"], type="Employee")
        node_colors.append("#85C1E9")  # Blue

    for _, row in teams.iterrows():
        G.add_node(row["id"], label=row["name"], type="Team")
        node_colors.append("#82E0AA")  # Green

    for _, row in projects.iterrows():
        G.add_node(row["id"], label=row["name"], type="Project")
        node_colors.append("#F9E79F")  # Yellow

    for _, row in relationships.iterrows():
        G.add_edge(row["from_id"], row["to_id"], label=row["relation"])

    # Better layout
    pos = nx.kamada_kawai_layout(G)

    plt.figure(figsize=(14, 9))

    nx.draw(
        G,
        pos,
        with_labels=False,
        node_size=2600,
        node_color=node_colors,
        edge_color="#444",
        arrows=True
    )

    nx.draw_networkx_labels(
        G,
        pos,
        nx.get_node_attributes(G, "label"),
        font_size=10,
        font_weight="bold"
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        nx.get_edge_attributes(G, "label"),
        font_size=9
    )

    plt.title("Workplace Knowledge Graph", fontsize=14)
    plt.axis("off")
    plt.show()






