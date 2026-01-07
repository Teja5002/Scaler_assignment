from faker import Faker
from utils.db import get_conn
from utils.dates import random_date
from datetime import datetime, timedelta
import uuid, random

fake = Faker()

# curated components
TASK_DATA = [

 # (ID, PROJECT, SECTION, ASSIGNEE, NAME, DESCRIPTION TYPE)
 ("TSK-0001", "PRJ-ENG-001", "SEC-ENG-01-TODO", "USR-0001",
  "Payment API - Fix - Retry Logic", "Implement exponential backoff"),

 ("TSK-0002", "PRJ-ENG-001", "SEC-ENG-01-IP", "USR-0002",
  "Auth Service - Improve - Token Refresh", "Align with RFC 9068"),


 ("TSK-0003", "PRJ-MKT-001", "SEC-MKT-01-ACT", "USR-0004",
  "Growth Campaign - Email Drip", "Create 6 emails avoiding weekends"),

 ("TSK-0004", "PRJ-OPS-001", "SEC-OPS-01-TODO", None,
  "Hiring - Prepare JD", "Use 3 years experience benchmark")
]

def generate_tasks(projects=None, sections=None, users=None):

    conn = get_conn()

    created_at = datetime.now()

    for t in TASK_DATA:

        task_id, project, section, assignee, name, desc = t

        due = created_at + timedelta(days=random.randint(2,20))

        completed = random.random() < 0.60

        completed_at = None
        if completed:
            completed_at = created_at + timedelta(days=random.randint(1,10))

        conn.execute(
          """
          INSERT INTO tasks
          (task_id, project_id, section_id, assignee_id,
           name, description, due_date,
           completed, created_at, completed_at)
          VALUES (?,?,?,?,?,?,?,?,?,?)
          """,
          (
            task_id,
            project,
            section,
            assignee,
            name,
            desc,
            due.isoformat(),
            int(completed),
            created_at.isoformat(),
            completed_at.isoformat() if completed_at else None
          )
        )

    conn.commit()
    conn.close()

    return [t[0] for t in TASK_DATA]
