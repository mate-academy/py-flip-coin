import random
import matplotlib.pyplot as plt


def flip_coin() -> None:
    result = {k: 0 for k in range(0, 11)}
    for _ in range(10000):
        heads = 0

        for flip in range(10):
            coin_flip = random.choice(["heads", "tails"])
            if coin_flip == "heads":
                heads += 1
        result[heads] += 1

    result = {
        k: (v / 10000) * 100
        for k, v in result.items()
    }
    return result


def draw_gaussian_distribution_graph(result: dict) -> None:
    x_coordinate = list(result.keys())
    y_coordinate = list(result.values())

    ticks_y = range(0, 101, 10)
    plt.ylim(0, 100)
    plt.yticks(ticks_y)
    plt.plot(x_coordinate, y_coordinate)

    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")

    plt.show()


result = flip_coin()
draw_gaussian_distribution_graph(result)
