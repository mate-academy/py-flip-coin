import random


def flip_coin(number_of_cases: int = 10000) -> dict:
    heads_counts = {heads: 0 for heads in range(11)}

    for _ in range(number_of_cases):
        heads = sum(random.choice((0, 1)) for _ in range(10))
        heads_counts[heads] += 1

    return {
        heads: round(count / number_of_cases * 100, 2)
        for heads, count in heads_counts.items()
    }
