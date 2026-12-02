import random


def flip_coin() -> dict:
    result = {heads: 0 for heads in range(11)}
    for _ in range(10000):
        heads = sum(random.randint(0, 1) for _ in range(10))
        result[heads] += 1
    return {
        heads: round(count / 10000 * 100, 2)
        for heads, count in result.items()
    }
