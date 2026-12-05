import random
import matplotlib.pyplot as plt
import numpy as np


def flip_coin() -> dict[int, float]:
    cases = 10000
    dictionary = {i: 0 for i in range(11)}

    for _ in range(cases):
        heads = sum([random.choice([0, 1]) for j in range(0, 10)])
        dictionary[heads] += 1

    for key in dictionary:
        dictionary[key] /= 100

    return dictionary


x_y_dict = flip_coin()
x_points = np.array([x for x in x_y_dict])
y_points = np.array([y for x, y in x_y_dict.items()])

plt.plot(x_points, y_points, "o")
plt.show()
