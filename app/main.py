import random


def flip_coin(times: int = 10000) -> dict:
    counts = {heads: 0 for heads in range(11)}
    for _ in range(times):
        heads = sum(
            random.choice(["heads", "tails"]) == "heads"
            for _ in range(10)
        )
        counts[heads] += 1
    return {
        heads: count / times * 100
        for heads, count in counts.items()
    }
