from rest_framework.decorators import api_view
from rest_framework.response import Response
from graph_app.graph_engine import get_graph


@api_view(["GET"])
def full_graph_view(request):
    """
    Returns the full software development graph as JSON.
    Nodes include projects, modules, tasks, employees, technologies.
    Edges include relationships like HAS_MODULE, HAS_TASK, ASSIGNED_TO, MANAGES, USES_TECH.
    """
    try:
        # Step 1: Build or fetch the graph
        G = get_graph(force_rebuild=True)

        # Step 2: Build nodes list safely
        nodes = [
            {
                "id": str(node),  # node ID as string
                "label": data.get("label", str(node)),  # fallback to ID
                "type": data.get("type", "unknown")    # default type
            }
            for node, data in G.nodes(data=True)
        ]

        # Step 3: Build edges list safely
        edges = [
            {
                "from": str(u),
                "to": str(v),
                "relation": d.get("relation", "related"),  # fallback
                "decorative": d.get("decorative", False)   # optional field for ReactFlow
            }
            for u, v, d in G.edges(data=True)
        ]

        # Step 4: Return structured JSON
        return Response({
            "nodes": nodes,
            "relationships": edges
        })

    except KeyError as ke:
        # Handles missing keys in graph data
        return Response({"error": f"Missing key in graph data: {ke}"}, status=400)

    except Exception as e:
        # Catch-all to prevent 500 errors
        return Response({"error": f"Server error: {str(e)}"}, status=500)


