import random

import matplotlib.pyplot as plt


def flip_coin() -> dict[int, float]:
    cases = 10000

    results = {i: 0 for i in range(11)}

    for _ in range(cases):
        heads = 0

        for _ in range(10):
            if random.choice([True, False]):
                heads += 1

        results[heads] += 1

    return {
        heads: round(count * 100 / cases, 2)
        for heads, count in results.items()
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()

    xx = list(distribution.keys())
    yy = list(distribution.values())

    plt.plot(xx, yy, marker="o")
    plt.title("Coin Flip Distribution")
    plt.xlabel("Number of Heads")
    plt.ylabel("Percentage")
    plt.grid(True)
    plt.show()
