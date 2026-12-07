import time
import csv

from algoritmspack.sorting import insertion_sort, merge_sort
from algoritmspack.generators import generate_random, generate_sorted, generate_reverse, generate_nearly_sorted, generate_duplicates

def measure_time(sort_function, numbers: list, runs: int = 5) -> float:
    """
    Возвращает среднее время выполнения функции сортировки в секундах
    """
    if type(runs) != int:
        raise TypeError('Количество повторов должно быть целым числом')

    if runs <= 0:
        raise ValueError('Количество повторов должно быть положительным')

    total_time = 0.0

    for _ in range(runs):
        data = numbers.copy()
        start = time.perf_counter()
        sort_function(data)
        total_time += time.perf_counter() - start

    return total_time / runs

def run_benchmark():
    list_sizes = [100, 1000, 10000]

    generators = [
        generate_random,
        generate_sorted,
        generate_reverse,
        generate_nearly_sorted,
        generate_duplicates
    ]

    sorts = [
        insertion_sort,
        merge_sort
    ]

    results = []

    for size in list_sizes:

        for genetator in generators:
            numbers = genetator(size, seed=43)

            for sort_function in sorts:
                average = measure_time(sort_function, numbers)

                results.append([
                    sort_function.__name__,
                    genetator.__name__,
                    size,
                    average
                ])

                print(
                    sort_function.__name__,
                    genetator.__name__,
                    size,
                    average
                )

    return results


def save_results(results):
    with open('benchmark_result.csv', 'w', newline='', encoding='utf-8') as file:
        
        writer = csv.writer(file)

        writer.writerow([
            'algoritm',
            'dataset',
            'size',
            'average_time'
        ])

        writer.writerows(results)


if __name__ == '__main__':
    results = run_benchmark()
    save_results(results)

    print('Результаты сохранены в файл benchmark_result.csv')