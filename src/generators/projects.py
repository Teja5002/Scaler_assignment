
from faker import Faker
import uuid, random, os
from datetime import datetime

# CORRECT IMPORT
from utils.db import get_conn
PROJECTS = [
 ("PRJ-ENG-001","TEAM-ENG-01","Payments Revamp"),
 ("PRJ-MKT-001","TEAM-MKT-01","Q4 Growth Campaign"),
 ("PRJ-OPS-001","TEAM-OPS-01","Incident Reduction")
]

def generate_projects(team_ids):

    conn=get_conn()
    project_ids=[]

    for pid, team, name in PROJECTS:
        conn.execute(
          "INSERT INTO projects(project_id,team_id,name,created_at)"
          " VALUES(?,?,?,?)",
          (pid, team, name, datetime.now().isoformat())
        )
        project_ids.append(pid)

    conn.commit()
    conn.close()

    return project_ids
