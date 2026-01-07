from utils.db import get_conn
from datetime import datetime
import uuid, random

# realistic workflow stages by domain
SECTION_DATA = [
 # Engineering project sections
 ("SEC-ENG-01-TODO", "PRJ-ENG-001", "To Do"),
 ("SEC-ENG-01-IP",   "PRJ-ENG-001", "In Progress"),
 ("SEC-ENG-01-DONE", "PRJ-ENG-001", "Done"),
 ("SEC-ENG-01-BLK",  "PRJ-ENG-001", "Blocked"),

 # Marketing project sections
 ("SEC-MKT-01-TODO", "PRJ-MKT-001", "Backlog"),
 ("SEC-MKT-01-ACT",  "PRJ-MKT-001", "Active"),
 ("SEC-MKT-01-RVW",  "PRJ-MKT-001", "Review"),
 ("SEC-MKT-01-DONE", "PRJ-MKT-001", "Published"),

 # Operations project sections
 ("SEC-OPS-01-TODO", "PRJ-OPS-001", "Queue"),
 ("SEC-OPS-01-ACT",  "PRJ-OPS-001", "Executing"),
 ("SEC-OPS-01-DONE", "PRJ-OPS-001", "Completed")
]

def generate_sections(projects=None):
    """
    Insert curated sections instead of random ones.
    Returns map: project_id → [section_ids]
    """
    conn = get_conn()
    m = {}

    for sid, project_id, name in SECTION_DATA:

        conn.execute(
            """
            INSERT INTO sections(section_id, project_id, name)
            VALUES (?,?,?)
            """,
            (sid, project_id, name)
        )

        m.setdefault(project_id, []).append(sid)

    conn.commit()
    conn.close()

    return m
