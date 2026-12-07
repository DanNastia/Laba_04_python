import random

def check_size(list_size):
    if type(list_size) != int:
        raise TypeError('Длина списка должна быть целым числом')
    if list_size < 0:
        raise ValueError('Длина списка не может быть отрицательной')


def generate_random(list_size, seed=None):
    check_size(list_size)

    generator = random.Random(seed)
    result = []

    for i in range(list_size):
        result.append(generator.randint(-list_size, list_size))

    return result

def generate_sorted(list_size, seed=None):
    check_size(list_size)

    return list(range(list_size))

def generate_reverse(list_size, seed=None):
    check_size(list_size)

    return list(range(list_size-1, -1, -1))

def generate_nearly_sorted(list_size, seed=None):

    result = generate_sorted(list_size)

    if list_size < 2:
        return result

    generator = random.Random(seed)
    swap = max(1, list_size // 10)

    for _ in range(swap):
        i = generator.randint(0, list_size - 2)
        result[i], result[i + 1] = result[i + 1], result[i]

    return result

#*
def generate_duplicates(list_size, seed=None):
    check_size(list_size)

    generator = random.Random(seed)
    limit = min(5, (list_size + 1) // 2)

    if limit == 0:
        limit = 1

    result = []

    for i in range(list_size):
        result.append(generator.randint(0, limit - 1))

    return result
