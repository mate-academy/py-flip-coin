
import random

import matplotlib.pyplot as plt


def flip_coin() -> dict:
    results = {heads: 0 for heads in range(11)}

    cases = 10000

    for _ in range(cases):
        heads = 0

        for _ in range(10):
            if random.choice(["heads", "tails"]) == "heads":
                heads += 1

        results[heads] += 1

    return {
        heads: round(count / cases * 100, 2)
        for heads, count in results.items()
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()

    number_of_heads = list(distribution.keys())
    percentages = list(distribution.values())

    plt.plot(number_of_heads, percentages, marker="o")
    plt.xlabel("Number of heads")
    plt.ylabel("Probability (%)")
    plt.title("Gaussian Distribution")
    plt.grid(True)
    plt.show()
