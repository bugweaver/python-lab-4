import random
from collections.abc import Callable


def validate_size(size: int) -> None:
    if size < 0:
        raise ValueError("Размер не может быть отрицательным")


def random_list(size: int, seed: int = 42) -> list[int]:
    validate_size(size)
    rng = random.Random(seed)

    return [rng.randint(-size, size) for _ in range(size)]


def sorted_list(size: int, seed: int = 42) -> list[int]:
    validate_size(size)

    return list(range(size))


def reversed_list(size: int, seed: int = 42) -> list[int]:
    validate_size(size)

    return list(range(size - 1, -1, -1))


def nearly_sorted_list(size: int, seed: int = 42) -> list[int]:
    validate_size(size)

    rng = random.Random(seed)
    result = list(range(size))

    if size < 2:
        return result

    swaps = max(1, size // 20)

    for _ in range(swaps):
        i = rng.randrange(size - 1)
        result[i], result[i + 1] = result[i + 1], result[i]

    return result


def duplicates_list(size: int, seed: int = 42) -> list[int]:
    validate_size(size)
    rng = random.Random(seed)

    return [rng.randint(0, 4) for _ in range(size)]


generators: dict[str, Callable[[int, int], list[int]]] = {
    "random": random_list,
    "sorted": sorted_list,
    "reversed": reversed_list,
    "nearly_sorted": nearly_sorted_list,
    "duplicates": duplicates_list,
}
