import random
import matplotlib.pyplot as plt


def flip_coin() -> dict:
    trials = 10000
    counts = {i: 0 for i in range(11)}

    for _ in range(trials):
        heads = sum(random.choice([0, 1]) for _ in range(10))
        counts[heads] += 1

    percentages = {
        k: round((v / trials) * 100, 2)
        for k, v in counts.items()
    }
    return percentages


def draw_gaussian_distribution_graph() -> None:
    results = flip_coin()
    heads_count = list(results.keys())
    percentages = list(results.values())

    plt.figure(figsize=(8, 5))
    plt.bar(heads_count, percentages, color="skyblue", edgecolor="black")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.title("Gaussian distribution")
    plt.xticks(heads_count)
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.show()


if __name__ == "__main__":
    print(flip_coin())
