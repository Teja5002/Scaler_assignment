import uuid
from utils.db import get_conn

def generate_custom_fields():
    conn=get_conn()
    fid=str(uuid.uuid4())
    conn.execute(
        "INSERT INTO custom_field_definitions VALUES (?,?,?)",
        (fid,"Priority","enum")
    )
    conn.commit(); conn.close()
    return fid
