import random

import matplotlib.pyplot as plt

NUMBER_OF_CASES = 10000
FLIPS_PER_CASE = 10


def flip_coin() -> dict[int, float]:
    heads_counts = {heads: 0 for heads in range(FLIPS_PER_CASE + 1)}
    for _ in range(NUMBER_OF_CASES):
        flips = random.getrandbits(FLIPS_PER_CASE)
        heads_counts[bin(flips).count("1")] += 1
    return {
        heads: count / NUMBER_OF_CASES * 100
        for heads, count in heads_counts.items()
    }


def draw_gaussian_distribution_graph() -> None:
    percentages = flip_coin()
    plt.plot(list(percentages.keys()), list(percentages.values()))
    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.xticks(range(FLIPS_PER_CASE + 1))
    plt.ylim(0, 100)
    plt.show()
