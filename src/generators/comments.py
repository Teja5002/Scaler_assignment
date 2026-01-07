import uuid
from datetime import datetime
from utils.db import get_conn

def generate_comments(task_ids, users):
    conn=get_conn()
    for t in task_ids[:500]:
        conn.execute("INSERT INTO comments VALUES (?,?,?,?,?)",
                     (str(uuid.uuid4()),t,users[0],
                      "Looks good",datetime.now().isoformat()))
    conn.commit(); conn.close()
