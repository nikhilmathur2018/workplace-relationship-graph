import pandas as pd
from .lancedb_client import get_db


def create_relationships():
    db = get_db()

    relationships = pd.DataFrame([
        # Reporting structure
        {
            "from_id": "E1",
            "to_id": "E2",
            "relation": "REPORTS_TO"
        },

        # Employee ↔ Team
        {
            "from_id": "E1",
            "to_id": "T1",
            "relation": "WORKS_IN"
        },
        {
            "from_id": "E2",
            "to_id": "T1",
            "relation": "MANAGES"
        },
        {
            "from_id": "E3",
            "to_id": "T2",
            "relation": "WORKS_IN"
        },

        # Employee ↔ Project
        {
            "from_id": "E1",
            "to_id": "P1",
            "relation": "WORKS_ON"
        },
        {
            "from_id": "E3",
            "to_id": "P2",
            "relation": "WORKS_ON"
        },

        # 🔗 Team ↔ Organization (NEW — this connects the graph)
        {
            "from_id": "O1",
            "to_id": "T1",
            "relation": "HAS_TEAM"
        },
        {
            "from_id": "O1",
            "to_id": "T2",
            "relation": "HAS_TEAM"
        }
    ])

    db.create_table("relationships", relationships, mode="overwrite")
    print("Relationships created")



