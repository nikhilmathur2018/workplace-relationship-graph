import pandas as pd
from django.db import connection


def load_table(table_name):
    try:
        return pd.read_sql(f"SELECT * FROM {table_name}", connection)
    except Exception:
        return None


def load_tables():
    return {
        "organizations": load_table("organizations"),   # ✅ FIXED
        "teams": load_table("teams"),
        "employees": load_table("employees"),
        "projects": load_table("projects"),
        "relationships": load_table("relationships"),
    }


