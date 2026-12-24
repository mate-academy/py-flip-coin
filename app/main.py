import random

import matplotlib.pyplot as plt


def flip_coin() -> dict:
    number_of_experiments = 10000
    number_of_flips = 10

    results = {heads: 0 for heads in range(number_of_flips + 1)}

    for _ in range(number_of_experiments):
        heads_count = 0

        for _ in range(number_of_flips):
            if random.choice(["heads", "tails"]) == "heads":
                heads_count += 1

        results[heads_count] += 1

    percentages = {
        heads: round(count / number_of_experiments * 100, 2)
        for heads, count in results.items()
    }

    return percentages


def draw_gaussian_distribution_graph(distribution: dict) -> None:
    numbers_of_heads = list(distribution.keys())
    percentages = list(distribution.values())

    plt.figure(figsize=(10, 6))

    plt.bar(numbers_of_heads, percentages)

    plt.title("Gaussian Distribution of Coin Flips")
    plt.xlabel("Number of Heads")
    plt.ylabel("Percentage (%)")

    plt.xticks(range(11))
    plt.grid(axis="y", linestyle="--", alpha=0.7)

    plt.show()
