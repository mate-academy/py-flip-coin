import random


def flip_coin() -> dict:
    dict_result = {head_number: 0.0 for head_number in range(11)}
    for _ in range(10000):
        number_head = 0
        for coin_flip in range(10):
            number_head += random.randint(0, 1)
        dict_result[number_head] += 1 / 100
    return dict_result
