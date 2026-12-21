import matplotlib.pyplot as plt
import random


def flip_coin() -> dict:
    cases = 10000
    results = {i: 0 for i in range(11)}
    for _ in range(cases):
        heads = sum(random.randint(0, 1) for _ in range(10))
        results[heads] += 1
    for key in results:
        results[key] = round((results[key] / cases) * 100, 2)
    return results


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()
    x_values = list(distribution.keys())
    y_values = list(distribution.values())

    plt.plot(x_values, y_values, marker="o")
    plt.title("Gaussian Distribution of Coin Flips")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage (%)")
    plt.xticks(x_values)
    plt.grid(True)
    plt.show()
