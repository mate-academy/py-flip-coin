import random
import matplotlib.pyplot as plt


def flip_coin() -> dict:
    total_cases = 10000
    results = {}

    for _ in range(total_cases):
        flips = [random.randint(0, 1) for _ in range(10)]
        heads_count = sum(flips)
        results[heads_count] = results.get(heads_count, 0) + 1

    percentages = {heads_count: round(cases / total_cases * 100, 2)
                   for heads_count, cases
                   in results.items()}
    return percentages


def draw_gaussian_distribution_graph() -> None:
    percentages = flip_coin()
    sorted_keys = sorted(percentages)
    percentage_values = [percentages[heads_count]
                         for heads_count
                         in sorted_keys]
    plt.plot(sorted_keys, percentage_values)
    plt.xlabel("Number of heads")
    plt.ylabel("Percentage of cases")
    plt.title("Gaussian distribution")
    plt.show()
