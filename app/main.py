import random


def flip_coin() -> dict:
    result = {i: 0 for i in range(11)}
    cases = 10000

    for _ in range(cases):
        heads = 0
        for _ in range(10):
            if random.randint(0, 1) == 1:
                heads += 1
        result[heads] += 1

    for key, count in result.items():
        result[key] = round(count / cases * 100, 2)

    return result
