import uuid
from utils.db import get_conn

def generate_tags():
    conn=get_conn()
    tags=[]
    for t in ["Bug","Urgent","Backend","Frontend"]:
        tid=str(uuid.uuid4())
        conn.execute("INSERT INTO tags VALUES (?,?)",(tid,t))
        tags.append(tid)
    conn.commit(); conn.close()
    return tags
