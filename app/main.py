import random

import matplotlib.pyplot as plt


FLIPS_PER_CASE = 10
CASES = 10_000


def flip_coin() -> dict[int, float]:
    heads_counts = {heads: 0 for heads in range(FLIPS_PER_CASE + 1)}

    for _ in range(CASES):
        heads = sum(random.randint(0, 1) for _ in range(FLIPS_PER_CASE))
        heads_counts[heads] += 1

    return {
        heads: round(count / CASES * 100, 2)
        for heads, count in heads_counts.items()
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()

    plt.plot(list(distribution.keys()), list(distribution.values()))
    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.xlim(0, FLIPS_PER_CASE)
    plt.ylim(0, 100)
    plt.xticks(range(FLIPS_PER_CASE + 1))
    plt.yticks(range(0, 101, 10))
    plt.show()


if __name__ == "__main__":
    print(flip_coin())
    draw_gaussian_distribution_graph()
