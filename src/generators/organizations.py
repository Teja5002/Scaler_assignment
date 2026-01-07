from utils.db import get_conn
from datetime import datetime

def generate_org():

    conn = get_conn()

    org_id = "ORG-EXAMPLE-0001"      # FIXED VALUE
    name = "Asana Simulation Corp"
    domain = "scalercorp.com"

    conn.execute(
        "INSERT INTO organizations(org_id,name,domain) VALUES(?,?,?)",
        (org_id, name, domain)
    )

    conn.commit()
    conn.close()

    return org_id
