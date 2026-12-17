import random

import matplotlib.pyplot as plt


def flip_coin() -> dict:
    number_of_cases = 10000
    results = {heads: 0 for heads in range(11)}

    for _ in range(number_of_cases):
        heads = sum(random.choice([0, 1]) for _ in range(10))
        results[heads] += 1

    return {
        heads: round(count / number_of_cases * 100, 2)
        for heads, count in results.items()
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()

    number_of_heads = list(distribution.keys())
    percentages = list(distribution.values())

    plt.plot(number_of_heads, percentages, marker="o")
    plt.title("Gaussian Distribution")
    plt.xlabel("Number of Heads")
    plt.ylabel("Percentage")
    plt.grid(True)
    plt.show()
