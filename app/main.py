import random


def flip_coin() -> dict:
    cases = 10_000
    result = {heads: 0 for heads in range(11)}
    coin_sides = ("HEAD", "TAIL")

    for _ in range(cases):
        head_count = 0
        for _ in range(10):
            if random.choice(coin_sides) == "HEAD":
                head_count += 1
        result[head_count] += 1

    return {
        head: round(count / cases * 100, 2)
        for head, count in result.items()
    }
