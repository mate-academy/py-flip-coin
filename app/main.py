import random

import numpy as np

import matplotlib.pyplot as plt


def flip_coin() -> dict:
    trials: int = 10000
    coin_dict = {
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
    for _ in range(trials):
        result_coin = 0
        for i in range(10):
            coin = random.randint(0, 1)
            result_coin += coin
        coin_dict[result_coin] += 1

    for key, value in coin_dict.items():
        coin_dict[key] = round((value / trials) * 100, 2)
    return coin_dict


def draw_gaussian_distribution_graph(coin_dict: dict) -> None:
    x_line = []
    y_line = []
    for key, value in coin_dict.items():
        x_line.append(key)
        y_line.append(value)

    x_l = np.array(x_line)
    y_l = np.array(y_line)

    plt.plot(x_l, y_l)
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")

    plt.show()


if __name__ == "__main__":
    coin_dict = flip_coin()
    draw_gaussian_distribution_graph(coin_dict)
