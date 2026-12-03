import random
import matplotlib.pyplot as plt


def flip_coin() -> dict:
    number_of_cases = 10000
    possibilities = {i: 0 for i in range(11)}
    for _ in range(number_of_cases):
        number_of_heads = 0
        for _ in range(10):
            number_of_heads += random.randint(0, 1)
        possibilities[number_of_heads] += 1
    return {heads: round(count / number_of_cases * 100, 2)
            for heads, count in possibilities.items()}


def draw_gaussian_distribution_graph(values: dict, title: str,
                                     x_label: str, y_label: str) -> None:
    x_points = list(values.keys())
    y_points = list(values.values())
    plt.plot(x_points, y_points)
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.show()


draw_gaussian_distribution_graph(flip_coin(),
                                 "Gaussian distribution",
                                 "Heads count",
                                 "Drop percentage %")
