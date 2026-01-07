from faker import Faker
import uuid, random, os
from datetime import datetime

# CORRECT IMPORT
from utils.db import get_conn

USERS = [
 ("USR-0001","Aarav Patel","Engineer"),
 ("USR-0002","Nisha Reddy","PM"),
 ("USR-0003","Rahul Mehta","Designer"),
 ("USR-0004","Kavya Singh","Marketing"),
 ("USR-0005","Amit Sharma","Operations")
]

def generate_users(org_id):

    conn = get_conn()
    user_ids=[]

    for uid, name, role in USERS:

        email = f"{uid.lower()}@scalercorp.com"

        conn.execute(
          "INSERT INTO users(user_id,org_id,full_name,email,role,created_at)"
          " VALUES(?,?,?,?,?,?)",
          (uid, org_id, name, email, role,
           datetime.now().isoformat())
        )

        user_ids.append(uid)

    conn.commit()
    conn.close()

    return user_ids
