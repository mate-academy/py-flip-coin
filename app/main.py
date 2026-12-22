import random

import matplotlib.pyplot as plt
import numpy as np


def flip_coin() -> dict[int, float]:
    results = {i: 0 for i in range(11)}
    for _ in range(10000):
        heads = 0
        for _ in range(10):
            result = random.choice(["heads", "tails"])
            if result == "heads":
                heads += 1
        results[heads] += 1
    for key, value in results.items():
        results[key] = round((value / 10000 * 100), 2)
    return results


def draw_gaussian_distribution_graph() -> None:
    results = flip_coin()
    xpoints = np.array(list(results.keys()))
    ypoints = np.array(list(results.values()))
    plt.plot(xpoints, ypoints)
    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.xticks(range(11))
    plt.yticks(range(0, 101, 10))
    plt.show()
