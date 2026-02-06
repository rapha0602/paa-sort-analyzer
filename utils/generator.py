import random

def generate_list(size):
    return [random.randint(0, 10000) for _ in range(size)]
