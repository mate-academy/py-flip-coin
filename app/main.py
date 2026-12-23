import matplotlib.pyplot as plt
import numpy as np


TRIALS = 100_000
FLIPS = 10


def flip_coin() -> dict[int, float]:
    rng = np.random.default_rng()
    heads = rng.binomial(FLIPS, 0.5, size=TRIALS)
    counts = np.bincount(heads, minlength=FLIPS + 1)
    return {
        number: round(int(count) * 100 / TRIALS, 2)
        for number, count in enumerate(counts)
    }


def draw_gaussian_distribution_graph() -> None:
    distribution = flip_coin()
    plt.plot(list(distribution), list(distribution.values()), marker="o")
    plt.xticks(list(distribution))
    plt.xlabel("Number of heads")
    plt.ylabel("Percentage of trials")
    plt.title(f"Heads in {FLIPS} fair coin flips")
    plt.show()
