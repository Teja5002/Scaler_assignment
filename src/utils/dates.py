from datetime import datetime, timedelta
import random

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

def due_date(created_at):
    r = random.random()
    if r < 0.1:
        return None
    return created_at + timedelta(days=random.choice([3,7,14,30,60]))
