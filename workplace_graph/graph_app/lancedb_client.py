import lancedb

DB_PATH = "lancedb_data"

def get_db():
    return lancedb.connect(DB_PATH)



