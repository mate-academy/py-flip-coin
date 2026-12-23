import random


def flip_coin() -> dict:
    cases = 10000
    results = {heads: 0 for heads in range(11)}

    for _ in range(cases):
        heads = sum(random.randint(0, 1) for _ in range(10))
        results[heads] += 1

    return {
        heads: round(count / cases * 100, 2)
        for heads, count in results.items()
    }


def draw_gaussian_distribution_graph() -> None:
    import matplotlib.pyplot as plt

    results = flip_coin()

    plt.plot(list(results.keys()), list(results.values()), color="blue")
    plt.title("Gaussian distribution")
    plt.xlabel("Heads count")
    plt.ylabel("Drop percentage %")
    plt.xlim(0, 10)
    plt.ylim(0, 100)
    plt.xticks(range(11))
    plt.yticks(range(0, 101, 10))
    plt.show()
