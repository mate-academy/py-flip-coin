import random


def flip_coin() -> dict:
    result = {}
    for num in range(11):
        result[num] = 0
    for _ in range(10000):
        count = 0
        for _ in range(10):
            coin = random.choice([True, False])
            if coin:
                count += 1
        result[count] = result[count] + 1
    for key, value in result.items():
        new_value = value / 100
        result[key] = new_value
    return result
