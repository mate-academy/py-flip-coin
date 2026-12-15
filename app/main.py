import random


def flip_coin() -> dict:
    result = {x: 0 for x in range(11)}
    for _ in range(10000):
        nr_heads = 0
        for attempt in range(10):
            flip_result = random.choice(["Head", "Not Head"])
            if flip_result == "Head":
                nr_heads += 1
        result[nr_heads] += 1
    result = {x: y / 100 for (x, y) in result.items()}
    return result
