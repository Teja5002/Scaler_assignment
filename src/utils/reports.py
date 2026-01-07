import sqlite3
from utils.db import get_conn

def print_table(title, rows):
    if not rows:
        print(title, ": EMPTY")
        return

    print("\n====", title, "====")
    cols = rows[0].keys()

    header = " | ".join(cols)
    print(header)
    print("-"*len(header))

    for r in rows[:10]:
        print(" | ".join(str(r[c]) for c in cols))


def fetch_as_rows(query):
    conn = get_conn()
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute(query)
    data = [dict(row) for row in cur.fetchall()]
    conn.close()
    return data


def show_output_report():

    stats = {
        "organizations": "SELECT * FROM organizations",
        "teams": "SELECT * FROM teams",
        "users": "SELECT user_id, full_name, role, created_at FROM users",
        "projects": "SELECT project_id, team_id, name FROM projects",
        "sections": "SELECT section_id, project_id, name FROM sections",
        "tasks": "SELECT task_id, assignee_id, due_date, completed FROM tasks",
        "comments": "SELECT comment_id, task_id, content FROM comments",
        "tags": "SELECT * FROM tags",
        "custom fields": "SELECT * FROM custom_field_definitions",
        "field values": "SELECT * FROM custom_field_values"
    }

    for name, q in stats.items():
        rows = fetch_as_rows(q)
        print_table(name, rows)

    # extra realism checks
    overdue = fetch_as_rows(
        "SELECT task_id, due_date FROM tasks WHERE due_date < date('now')"
    )

    unassigned = fetch_as_rows(
        "SELECT task_id FROM tasks WHERE assignee_id IS NULL"
    )

    print("\nOverdue tasks count:", len(overdue))
    print("Unassigned tasks count:", len(unassigned))
