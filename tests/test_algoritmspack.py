import pytest
from algoritmspack.recursion import gcd_recursive, gcd_iterative
from algoritmspack.sorting import insertion_sort, merge_sort
from algoritmspack.stack import Stack
from algoritmspack.generators import generate_random,generate_sorted, generate_reverse, generate_nearly_sorted, generate_duplicates


def test_gcd_iterative():
    assert gcd_iterative(84, 36) == 12


def test_gcd_recursion():
    assert gcd_recursive(84, 36) == 12


def test_gcd_zero():
    assert gcd_iterative(25, 0) == 25
    assert gcd_recursive(25, 0) == 25
    assert gcd_iterative(0, 25) == 25
    assert gcd_recursive(0, 25) == 25


def test_gcd_negative():
    assert gcd_iterative(-84, 36) == 12
    assert gcd_recursive(-84, 36) == 12
    assert gcd_iterative(-84, -36) == 12
    assert gcd_recursive(-84, -36) == 12


def test_gcd_two_zeros():
    with pytest.raises(ValueError):
        gcd_iterative(0, 0)

    with pytest.raises(ValueError):
        gcd_recursive(0, 0)


def test_gcd_wrong_type():
    with pytest.raises(TypeError):
        gcd_iterative("14", 28)

    with pytest.raises(TypeError):
        gcd_recursive("14", 28)


#блок тестов для sorting
def test_sorting_empty():
    assert insertion_sort([]) == []
    assert merge_sort([]) == []


def test_sorting_one_element():
    assert insertion_sort([42]) == [42]
    assert merge_sort([42]) == [42]


def test_sorting_sorted():
    assert insertion_sort([10, 20, 30]) == [10, 20, 30]
    assert merge_sort([10, 20, 30]) == [10, 20, 30]


def test_sorting_reverse():
    assert insertion_sort([9, 7, 4]) == [4, 7, 9]
    assert merge_sort([9, 7, 4]) == [4, 7, 9]


def test_sorting_duplicates():
    assert insertion_sort([8, 4, 8, 5]) == [4, 5, 8, 8]
    assert merge_sort([8, 4, 8, 5]) == [4, 5, 8, 8]


def test_sorting_negative():
    assert insertion_sort([-10, 6, -15, 0]) == [-15, -10, 0, 6]
    assert merge_sort([-10, 6, -15, 0]) == [-15, -10, 0, 6]


def test_sorting_float():
    assert insertion_sort([4.75, -3.25, 0]) == [-3.25, 0, 4.75]
    assert merge_sort([4.75, -3.25, 0]) == [-3.25, 0, 4.75]


def test_sorting_original_list():
    numbers = [15, 4, 9]

    insertion_sort(numbers)
    assert numbers == [15, 4, 9]

    merge_sort(numbers)
    assert numbers == [15, 4, 9]


def test_sorting_wrong_type():
    with pytest.raises(TypeError):
        insertion_sort([7, "12", 3])

    with pytest.raises(TypeError):
        merge_sort([7, "12", 3])
