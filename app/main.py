import random


def flip_coin() -> dict[int, float]:
    cases = 100000
    counts = {heads: 0 for heads in range(11)}

    for _ in range(cases):
        heads = sum(random.randint(0, 1) for _ in range(10))
        counts[heads] += 1

    return {
        heads: round(count / cases * 100, 3)
        for heads, count in counts.items()
    }


def draw_gaussian_distribution_graph() -> None:
    import matplotlib.pyplot as plt

    distribution = flip_coin()

    plt.plot(list(distribution), list(distribution.values()), marker="o")
    plt.title("Distribution of heads in 10 coin flips")
    plt.xlabel("Number of heads")
    plt.ylabel("Percentage (%)")
    plt.xticks(range(11))
    plt.grid(True)
    plt.show()
