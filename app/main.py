from random import getrandbits

import matplotlib.pyplot as plt


def flip_coin() -> dict[int, float]:
    flips_per_trial = 10
    trials = 20_000
    counts = [0] * (flips_per_trial + 1)

    for _ in range(trials):
        # Each random bit represents one fair coin flip.
        heads = getrandbits(flips_per_trial).bit_count()
        counts[heads] += 1

    return {
        heads: count * 100 / trials
        for heads, count in enumerate(counts)
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()
    heads = list(distribution)
    percentages = list(distribution.values())

    _, axes = plt.subplots()
    axes.plot(heads, percentages, marker="o")
    axes.set_title("Heads in 10 coin flips")
    axes.set_xlabel("Number of heads")
    axes.set_ylabel("Percentage of trials (%)")
    axes.set_xticks(heads)
    plt.show()
