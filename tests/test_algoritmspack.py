import pytest
from algoritmspack.recursion import gcd_recursive, gcd_iterative
from algoritmspack.sorting import insertion_sort, merge_sort
from algoritmspack.stack import Stack
from algoritmspack.generators import generate_random,generate_sorted, generate_reverse, generate_nearly_sorted, generate_duplicates

#блок тестов на recursion
def test_gcd_iterative():
    assert gcd_iterative(48, 18) == 6


def test_gcd_recursion():
    assert gcd_recursive(48, 18) == 6


def test_gcd_zero():
    assert gcd_iterative(10, 0) == 10
    assert gcd_recursive(10, 0) == 10
    assert gcd_iterative(0, 10) == 10
    assert gcd_recursive(0, 10) == 10


def test_gcd_negative():
    assert gcd_iterative(-48, 18) == 6
    assert gcd_recursive(-48, 18) == 6
    assert gcd_iterative(-48, -18) == 6
    assert gcd_recursive(-48, -18) == 6


def test_gcd_two_zeros():
    with pytest.raises(ValueError):
        gcd_iterative(0, 0)

    with pytest.raises(ValueError):
        gcd_recursive(0, 0)


def test_gcd_wrong_type():
    with pytest.raises(TypeError):
        gcd_iterative("5", 10)

    with pytest.raises(TypeError):
        gcd_recursive("5", 10)


#блок тестов для sorting
def test_sorting_empty():
    assert insertion_sort([]) == []
    assert merge_sort([]) == []


def test_sorting_one_element():
    assert insertion_sort([5]) == [5]
    assert merge_sort([5]) == [5]


def test_sorting_sorted():
    assert insertion_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]


def test_sorting_reverse():
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]
    assert merge_sort([3, 2, 1]) == [1, 2, 3]


def test_sorting_duplicates():
    assert insertion_sort([3, 1, 3, 2]) == [1, 2, 3, 3]
    assert merge_sort([3, 1, 3, 2]) == [1, 2, 3, 3]


def test_sorting_negative():
    assert insertion_sort([-2, 3, -5, 0]) == [-5, -2, 0, 3]
    assert merge_sort([-2, 3, -5, 0]) == [-5, -2, 0, 3]


def test_sorting_float():
    assert insertion_sort([2.5, -1.5, 0]) == [-1.5, 0, 2.5]
    assert merge_sort([2.5, -1.5, 0]) == [-1.5, 0, 2.5]


def test_sorting_original_list():
    numbers = [3, 1, 2]

    insertion_sort(numbers)
    assert numbers == [3, 1, 2]

    merge_sort(numbers)
    assert numbers == [3, 1, 2]


def test_sorting_wrong_type():
    with pytest.raises(TypeError):
        insertion_sort(123)

    with pytest.raises(TypeError):
        merge_sort(123)


def test_sorting_incomparable_elements():
    with pytest.raises(TypeError):
        insertion_sort([1, 'a'])

    with pytest.raises(TypeError):
        merge_sort([1, 'a'])


#блок тестов на stack

def test_stack_empty():
    stack = Stack()

    assert len(stack) == 0
    assert bool(stack) == False


def test_stack_push():
    stack = Stack()

    stack.push(10)
    stack.push(20)

    assert len(stack) == 2
    assert stack.peek() == 20


def test_stack_pop():
    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    assert stack.pop() == 30
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert len(stack) == 0


def test_stack_peek():
    stack = Stack()

    stack.push(10)

    assert stack.peek() == 10
    assert len(stack) == 1


def test_stack_bool():
    stack = Stack()

    assert bool(stack) == False

    stack.push(0)

    assert bool(stack) == True

    stack.pop()

    assert bool(stack) == False


def test_stack_empty_pop():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()


def test_stack_empty_peek():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.peek()


def test_stack_different_types():
    stack = Stack()

    stack.push(-10)
    stack.push('hello')
    stack.push(2.5)

    assert stack.pop() == 2.5
    assert stack.pop() == 'hello'
    assert stack.pop() == -10


def test_stack_independent():
    stack1 = Stack()
    stack2 = Stack()

    stack1.push(10)

    assert len(stack1) == 1
    assert len(stack2) == 0


#блок по generators

def test_generators_empty():
    assert generate_random(0) == []
    assert generate_sorted(0) == []
    assert generate_reverse(0) == []
    assert generate_nearly_sorted(0) == []
    assert generate_duplicates(0) == []


def test_generators_one_element():
    assert len(generate_random(1)) == 1
    assert generate_sorted(1) == [0]
    assert generate_reverse(1) == [0]
    assert generate_nearly_sorted(1) == [0]
    assert generate_duplicates(1) == [0]


def test_generators_size():
    assert len(generate_random(100)) == 100
    assert len(generate_sorted(100)) == 100
    assert len(generate_reverse(100)) == 100
    assert len(generate_nearly_sorted(100)) == 100
    assert len(generate_duplicates(100)) == 100


def test_generators_sorted():
    assert generate_sorted(5) == [0, 1, 2, 3, 4]


def test_generators_reverse():
    assert generate_reverse(5) == [4, 3, 2, 1, 0]


def test_generators_nearly_sorted():
    result = generate_nearly_sorted(100, 42)

    assert sorted(result) == generate_sorted(100)
    assert result != generate_sorted(100)


def test_generators_duplicates():
    result = generate_duplicates(100, 42)

    assert len(set(result)) <= 5


def test_generators_seed():
    assert generate_random(100, 42) == generate_random(100, 42)

    assert generate_nearly_sorted(100, 42) == generate_nearly_sorted(100, 42)

    assert generate_duplicates(100, 42) == generate_duplicates(100, 42)


def test_generators_negative_size():
    with pytest.raises(ValueError):
        generate_random(-5)


def test_generators_wrong_type():
    with pytest.raises(TypeError):
        generate_random('5')