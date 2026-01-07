import sqlite3
import os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DB_PATH = os.path.join(ROOT_DIR, "output", "asana_simulation.sqlite")

def get_conn():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    """
    Ensures clean database on every run — avoids
    'table already exists' error as mentioned in PDF requirement
    for runnable setup.
    """
    # DELETE OLD DATABASE FILE
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = get_conn()

    schema_file = os.path.join(ROOT_DIR, "schema.sql")

    with open(schema_file, "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()
