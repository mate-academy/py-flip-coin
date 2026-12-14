import random

import matplotlib.pyplot as plt

CASES = 10000
FLIPS = 10


def flip_coin() -> dict[int, float]:
    heads_counter = {heads: 0 for heads in range(FLIPS + 1)}
    for _ in range(CASES):
        heads_dropped = sum(random.randint(0, 1) for _ in range(FLIPS))
        heads_counter[heads_dropped] += 1
    return {
        heads: round(count * 100 / CASES, 2)
        for heads, count in heads_counter.items()
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()
    plt.plot(
        list(distribution.keys()),
        list(distribution.values()),
        color="blue",
    )
    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.xticks(range(FLIPS + 1))
    plt.ylim(0, 100)
    plt.show()
