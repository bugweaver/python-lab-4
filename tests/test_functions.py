from collections.abc import Callable
from typing import cast

import pytest

from algoritms.functions import (
    fibonacci_iterative,
    fibonacci_recursive,
    insertion_sort,
    merge_sort,
)


@pytest.mark.parametrize(
    "algorithm", [fibonacci_iterative, fibonacci_recursive]
)
@pytest.mark.parametrize(
    "n, expected",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (5, 5),
        (10, 55),
        (13, 233),
        (20, 6765),
    ],
)
def test_fibonacci(
    algorithm: Callable[[int], int],
    n: int,
    expected: int,
) -> None:
    assert algorithm(n) == expected


@pytest.mark.parametrize(
    "algorithm", [fibonacci_iterative, fibonacci_recursive]
)
def test_fibonacci_negative(
    algorithm: Callable[[int], int],
) -> None:
    with pytest.raises(ValueError):
        algorithm(-1)


@pytest.mark.parametrize(
    "algorithm", [fibonacci_iterative, fibonacci_recursive]
)
@pytest.mark.parametrize("value", ["5", 2.5, True, None])
def test_fibonacci_invalid_type(
    algorithm: Callable[[int], int],
    value: object,
) -> None:
    with pytest.raises(TypeError):
        algorithm(cast(int, value))


@pytest.mark.parametrize(
    "algorithm", [insertion_sort, merge_sort]
)
@pytest.mark.parametrize(
    "lst",
    [
        [],
        [5],
        [5, 3, 8, 1, 2],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 1, 3, 1, 3],
        [-5, -1, 0, -3, 2],
        [7, 7, 7, 7],
    ],
)
def test_sorting(
    algorithm: Callable[[list[int]], list[int]],
    lst: list[int],
) -> None:
    original = lst.copy()
    expected = sorted(lst)

    result = algorithm(lst)

    assert result == expected
    assert lst == original
    assert result is not lst


@pytest.mark.parametrize(
    "algorithm", [insertion_sort, merge_sort]
)
def test_sorting_invalid_type(
    algorithm: Callable[[list[int]], list[int]],
) -> None:
    with pytest.raises(TypeError):
        algorithm(cast(list[int], [1, "abc"]))
