import random
import matplotlib.pyplot as plt


def flip_coin() -> dict[int, float]:
    trails = 10_000
    resultat = {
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
        10: 0,
    }
    for _ in range(0, trails):
        orel = 0
        for i in range(0, 10):
            if random.choice([0, 1]) == 1:
                orel += 1
        resultat[orel] += 1
    return {
        key: resultat[key] / 100 for key in resultat
    }


def draw_gaussian_distribution_graph(distribution: dict[int, float]) -> None:
    plt.bar(distribution.keys(), distribution.values())
    plt.title("flip coins")
    plt.xlabel("orel")
    plt.ylabel("trail")
    plt.show()
