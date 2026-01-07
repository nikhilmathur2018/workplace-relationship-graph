from django.urls import path
from .views import full_graph_view
from . import api_views

urlpatterns = [
    # Existing reporting, analysis, workload endpoints
    path("reporting-chain/<str:employee_name>/", api_views.reporting_chain_view),
    path("impact-analysis/<str:employee_name>/", api_views.impact_analysis_view),
    path("team-workload/<str:team_name>/", api_views.team_workload_view),
    path("critical-employees/", api_views.critical_employees_view),
    path("single-point-of-failure/", api_views.single_point_of_failure_view),

    # Graph visualization endpoints
    path("graph/visualize/", api_views.graph_visualize_view),  # optional old endpoint
    path("graph/full/", full_graph_view),  # ✅ recommended for ReactFlow demo
]


