import random

import matplotlib.pyplot as plt


def flip_coin(number_of_cases: int = 20000) -> dict:
    heads_counts = {heads: 0 for heads in range(11)}

    for _ in range(number_of_cases):
        heads = sum(random.choices([0, 1], k=10))
        heads_counts[heads] += 1

    return {
        heads: round(count / number_of_cases * 100, 2)
        for heads, count in heads_counts.items()
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()

    plt.plot(list(distribution.keys()), list(distribution.values()))
    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.xlim(0, 10)
    plt.ylim(0, 100)
    plt.show()
