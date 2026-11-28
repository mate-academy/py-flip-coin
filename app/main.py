import random

import matplotlib.pyplot as plt


def flip_coin() -> dict:
    cases = 10000
    results = {heads: 0 for heads in range(11)}

    for _ in range(cases):
        heads = sum(random.randint(0, 1) for _ in range(10))
        results[heads] += 1

    return {
        heads: count / cases * 100
        for heads, count in results.items()
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()
    plt.plot(list(distribution.keys()), list(distribution.values()))
    plt.xlabel("Number of heads")
    plt.ylabel("Percentage of cases, %")
    plt.title("Gaussian distribution of coin flips")
    plt.show()
