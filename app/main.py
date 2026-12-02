import random
import matplotlib.pyplot as plt


def flip_coin() -> dict[int, float]:
    trials = random.randint(10000, 20000)
    heads_counts = {count: 0 for count in range(11)}
    for trial in range(trials):
        heads = 0
        for _ in range(10):
            if random.randint(0, 1) == 1:
                heads += 1
        heads_counts[heads] += 1
    for heads, count in heads_counts.items():
        heads_counts[heads] = round(count / trials * 100, 2)
    return heads_counts


def draw_gaussian_distribution_graph(
        distribution: dict[int, float] | None = None
) -> None:
    if distribution is None:
        distribution = flip_coin()
    heads = list(distribution.keys())
    percentages = list(distribution.values())
    plt.plot(heads, percentages, marker="o")
    plt.xlabel("Heads count")
    plt.ylabel("Percentage")
    plt.title("Gaussian distribution")
    plt.show()
