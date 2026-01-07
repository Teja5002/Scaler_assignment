import random

def weighted(items, weights):
    return random.choices(items, weights=weights, k=1)[0]
