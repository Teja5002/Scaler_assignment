from faker import Faker
import uuid, random, os
from datetime import datetime

# CORRECT IMPORT
from utils.db import get_conn

TEAM_DATA = [
  ("TEAM-ENG-01", "Engineering"),
  ("TEAM-MKT-01", "Marketing"),
  ("TEAM-OPS-01", "Operations"),
  ("TEAM-PRD-01", "Product")
]

def generate_teams(org_id):

    conn = get_conn()

    team_ids = []
    for tid, name in TEAM_DATA:
        conn.execute(
          "INSERT INTO teams(team_id,org_id,name) VALUES(?,?,?)",
          (tid, org_id, name)
        )
        team_ids.append(tid)

    conn.commit()
    conn.close()

    return team_ids
