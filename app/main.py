import random
import matplotlib.pyplot as plt
import numpy as np
from typing import Callable


def flip_coin() -> dict:
    flips_number = {
        0: 0,
        1: 0,
        2: 0,
        3: 0,
        4: 0,
        5: 0,
        6: 0,
        7: 0,
        8: 0,
        9: 0,
        10: 0
    }

    coin = ["heads", "tails"]

    for _ in range(10000):
        heads_counter = 0
        for i in range(10):
            flip = random.choice(coin)
            if flip == "heads":
                heads_counter += 1
        flips_number[heads_counter] += 1

    flips_percentage = {}

    for key, value in flips_number.items():
        flips_percentage[key] = round((value / 100), 2)

    return flips_percentage


def draw_gaussian_distribution_graph(func: Callable) -> None:
    flips_percentage = func()

    x_list = []
    y_list = []

    for key, value in flips_percentage.items():
        x_list.append(key)
        y_list.append(value)

    xpoints = np.array(x_list)
    ypoints = np.array(y_list)

    plt.plot(xpoints, ypoints)

    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")

    plt.show()
