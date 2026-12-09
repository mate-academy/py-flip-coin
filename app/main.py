import random
import matplotlib.pyplot as plt


def flip_coin() -> dict:
    coin_flip = ["head", "tail"]
    big_dict = {0: 0, 1: 0, 2: 0, 3: 0,
                4: 0, 5: 0, 6: 0, 7: 0, 8: 0, 9: 0, 10: 0}

    num_tries = 10000
    for outer in range(num_tries):
        head_results = 0
        for inner in range(10):
            if random.choice(coin_flip) == "head":
                head_results += 1
        big_dict[head_results] += 1
    out_dict = {key: value * 100 / num_tries
                for key, value in big_dict.items()}
    return out_dict


def draw_gaussian_distribution_graph() -> None:
    results = flip_coin()
    x_axis = list(results.keys())  # number of heads: 0–10
    y_axis = list(results.values())  # percentages
    plt.plot(x_axis, y_axis, marker="o")
    plt.xlabel("Number of heads")
    plt.ylabel("Percentage")
    plt.title("Coin-flip distribution")
    plt.grid()
    plt.show()
