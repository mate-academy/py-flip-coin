import random
import matplotlib.pyplot as plt


def flip_coin(number: int = 10000) -> dict:
    result = {i: 0 for i in range(11)}

    for _ in range(number):
        heads_count = 0

        for _ in range(10):
            coin = random.choice(["heads", "tails"])

            if coin == "heads":
                heads_count += 1

        result[heads_count] += 1

    for key, value in result.items():
        result[key] = value / number * 100

    return result


def draw_gaussian_distribution_graph(result: dict) -> None:
    xpoints = result.keys()
    ypoints = result.values()
    plt.plot(xpoints, ypoints, color="blue")
    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.ylim(0, 100)
    plt.show()


results = flip_coin()
draw_gaussian_distribution_graph(results)
