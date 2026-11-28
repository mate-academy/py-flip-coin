import random


def flip_coin() -> dict[int, float]:
    number_of_cases = 10000
    results = {heads: 0 for heads in range(11)}

    for _ in range(number_of_cases):
        heads = 0

        for _ in range(10):
            if random.choice([True, False]):
                heads += 1

        results[heads] += 1

    return {
        heads: count / number_of_cases * 100
        for heads, count in results.items()
    }


def draw_gaussian_distribution_graph() -> None:
    import matplotlib.pyplot as plt

    distribution = flip_coin()

    plt.plot(
        distribution.keys(),
        distribution.values(),
        marker="o"
    )
    plt.xlabel("Number of heads")
    plt.ylabel("Percentage")
    plt.title("Coin Flip Distribution")
    plt.show()
