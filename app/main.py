import random


def flip_coin() -> dict:
    coin_dict = {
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
        10: 0
    }
    for _ in range(10000):
        result_coin = 0
        for i in range(10):
            coin = random.randint(0, 1)
            result_coin += coin
        coin_dict[result_coin] += 1

    for key, value in coin_dict.items():
        coin_dict[key] = round((value / 10000) * 100, 2)
    return coin_dict
