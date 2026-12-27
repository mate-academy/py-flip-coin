import random


def flip_coin() -> dict:
    experiments = 10000
    results = {heads: 0 for heads in range(11)}

    for _ in range(experiments):
        heads = sum(random.randint(0, 1) for _ in range(10))
        results[heads] += 1

    return {
        heads: round(count / experiments * 100, 2)
        for heads, count in results.items()
    }
