import random
import matplotlib.pyplot as plt


def flip_coin() -> dict:
    count_cases = 10000
    result = {heads: 0 for heads in range(11)}

    for _ in range(count_cases):
        coin_heads = 0
        for _ in range(10):
            choice = random.choice(["heads", "tails"])
            if choice == "heads":
                coin_heads += 1

        result[coin_heads] += 1

    dict_result = {}
    for heads, count in result.items():
        dict_result[heads] = round(count * 100 / count_cases, 2)
    return dict_result


def draw_gaussian_distribution_graph() -> None:
    dict_result = flip_coin()

    plt.plot(dict_result.keys(), dict_result.values())

    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.title("Gaussian Distribution")
    plt.show()
