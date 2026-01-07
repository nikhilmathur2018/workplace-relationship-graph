import traceback
from rest_framework.decorators import api_view
from rest_framework.response import Response
from graph_app.graph_engine import get_graph
from .advanced_queries import (
    full_reporting_chain,
    impact_analysis,
    critical_employees,
    team_workload,
    single_point_of_failure
)

# -------------------------
# Existing endpoints
# -------------------------
@api_view(["GET"])
def reporting_chain_view(request, employee_name):
    try:
        return Response({
            "employee": employee_name,
            "reporting_chain": full_reporting_chain(employee_name)
        })
    except Exception as e:
        traceback.print_exc()
        return Response({"error": str(e)}, status=500)


@api_view(["GET"])
def impact_analysis_view(request, employee_name):
    try:
        return Response({
            "employee": employee_name,
            "impacted_entities": impact_analysis(employee_name)
        })
    except Exception as e:
        traceback.print_exc()
        return Response({"error": str(e)}, status=500)


@api_view(["GET"])
def critical_employees_view(request):
    try:
        top_n = int(request.GET.get("top_n", 3))
        return Response({
            "top_critical_employees": critical_employees(top_n)
        })
    except Exception as e:
        traceback.print_exc()
        return Response({"error": str(e)}, status=500)


@api_view(["GET"])
def team_workload_view(request, team_name):
    try:
        return Response(team_workload(team_name))
    except Exception as e:
        traceback.print_exc()
        return Response({"error": str(e)}, status=500)


@api_view(["GET"])
def single_point_of_failure_view(request):
    try:
        min_connections = int(request.GET.get("min_connections", 2))
        return Response({
            "single_point_of_failure": single_point_of_failure(min_connections)
        })
    except Exception as e:
        traceback.print_exc()
        return Response({"error": str(e)}, status=500)


# -------------------------
# Graph visualization endpoint
# -------------------------
@api_view(["GET"])
def graph_visualize_view(request):
    try:
        G = get_graph(force_rebuild=True)  # always rebuild

        nodes = []
        edges = []

        for node_id, data in G.nodes(data=True):
            nodes.append({
                "id": node_id,
                "label": data.get("label"),
                "type": data.get("type"),
                "team_id": data.get("team_id")  # optional for projects/employees
            })

        for src, tgt, data in G.edges(data=True):
            edges.append({
                "from": src,
                "to": tgt,
                "relation": data.get("relation")
            })

        return Response({
            "nodes": nodes,
            "relationships": edges
        })

    except Exception as e:
        traceback.print_exc()
        return Response({"error": str(e)}, status=500)


