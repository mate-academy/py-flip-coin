import random

NUMBER_OF_COINS = 10
NUMBER_OF_TRIALS = 50_000


def flip_coin() -> dict:
    heads_count = {heads: 0 for heads in range(NUMBER_OF_COINS + 1)}

    for _ in range(NUMBER_OF_TRIALS):
        heads = bin(random.getrandbits(NUMBER_OF_COINS)).count("1")
        heads_count[heads] += 1

    return {
        heads: round(count / NUMBER_OF_TRIALS * 100, 2)
        for heads, count in heads_count.items()
    }
