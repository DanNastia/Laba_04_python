
def insertion_sort(numbers):
    """
    Возвращает новый отсортированный по возрастанию список
    Исходный список не изменяется
    """
    if type(numbers) is not list:
        raise TypeError('Водные данные должны быть списком элементов')

    working_list = numbers.copy()

    for i in range(1, len(working_list)):

        current = working_list[i]
        j = i - 1
        while j >= 0 and current < working_list[j]:
            working_list[j + 1] = working_list[j]
            j -= 1
        working_list[j + 1] = current

    return working_list

def merge_sort(numbers):
    """
    Сортирует список элементов по возрастанию методом Merge Sort
    Алгоритм рекурсивно делит входной список пополам до подсписков длиной 
    в 1 элемент, после чего последовательно объединяет их в отсортированном 
    порядке
    """

    if type(numbers) is not list:
        raise TypeError('Входные данные должны быть списком')
    
    if len(numbers) <= 1:
        return numbers.copy()

    mid = len(numbers) // 2

    left = merge_sort(numbers[:mid])
    right = merge_sort(numbers[mid:])

    result = []
    i ,j = 0, 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result

