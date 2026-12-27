import random
import matplotlib.pyplot as plt


def flip_coin(cases: int = 10_000) -> dict[int, float]:
    first_dict = {}
    for i in range(11):
        first_dict[i] = 0
    for _ in range(cases):
        coin_toss = 0
        for i in range(10):
            result = random.randint(0, 1)
            if result == 1:
                coin_toss += 1
        first_dict[coin_toss] += 1
    for heads in first_dict:
        first_dict[heads] = first_dict[heads] / cases * 100
    return first_dict


def draw_gaussian_distribution_graph(
        distribution: dict[int, float]
) -> None:
    x_axis = list(distribution.keys())
    y_axis = list(distribution.values())
    plt.plot(x_axis, y_axis)
    plt.title("Distribution of coins")
    plt.xlabel("Number of heads")
    plt.ylabel("Frequency(%)")
    plt.show()


draw_gaussian_distribution_graph(flip_coin())
