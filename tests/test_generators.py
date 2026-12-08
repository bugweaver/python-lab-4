from collections.abc import Callable

import pytest

from algoritms.generators import (
    duplicates_list,
    generators,
    nearly_sorted_list,
    reversed_list,
    sorted_list,
)


@pytest.mark.parametrize("generator", list(generators.values()))
@pytest.mark.parametrize("size", [0, 1, 10, 100, 1000])
def test_size(
    generator: Callable[[int, int], list[int]],
    size: int,
) -> None:
    assert len(generator(size, 42)) == size


@pytest.mark.parametrize("generator", list(generators.values()))
def test_reproducibility(
    generator: Callable[[int, int], list[int]],
) -> None:
    assert generator(100, 42) == generator(100, 42)


@pytest.mark.parametrize("generator", list(generators.values()))
def test_negative_size(
    generator: Callable[[int, int], list[int]],
) -> None:
    with pytest.raises(ValueError):
        generator(-1, 42)


def test_sorted_list() -> None:
    assert sorted_list(5) == [0, 1, 2, 3, 4]


def test_reversed_list() -> None:
    assert reversed_list(5) == [4, 3, 2, 1, 0]


def test_nearly_sorted_list() -> None:
    result = nearly_sorted_list(100)

    assert sorted(result) == list(range(100))

    misplaced = sum(value != index for index, value in enumerate(result))

    assert misplaced <= 10


def test_duplicates_list() -> None:
    result = duplicates_list(100)

    assert len(set(result)) <= 5
    assert len(result) == 100
