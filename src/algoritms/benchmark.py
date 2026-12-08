import csv
from collections.abc import Callable
from math import log2
from pathlib import Path
from statistics import median
from time import perf_counter_ns

from algoritms.functions import insertion_sort, merge_sort
from algoritms.generators import generators

algorithms: dict[str, Callable[[list[int]], list[int]]] = {
    "insertion": insertion_sort,
    "merge": merge_sort,
}


def expected_complexity(algorithm: str, dataset: str) -> str:
    if algorithm == "merge":
        return "O(n log n)"

    if dataset in ("sorted", "nearly_sorted"):
        return "O(n)"

    return "O(n^2)"


def expected_work(n: int, complexity: str) -> float:
    if complexity == "O(n)":
        return float(n)

    if complexity == "O(n^2)":
        return float(n**2)

    return n * max(1.0, log2(n))


def run_benchmark(
    output: Path = Path("benchmark.csv"),
    sizes: tuple[int, ...] = (100, 1000, 10000),
    repeats: int = 5,
    seed: int = 42,
) -> None:
    if repeats < 5:
        raise ValueError("Необходимо минимум 5 повторов")

    if any(size < 1 for size in sizes):
        raise ValueError("Размеры должны быть положительными")

    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(
            [
                "algorithm",
                "dataset",
                "size",
                "repeats",
                "median_ms",
                "complexity",
                "measured_growth",
                "expected_growth",
            ]
        )

        for name, algorithm in algorithms.items():
            for dataset, generator in generators.items():
                previous_time: float | None = None
                previous_size: int | None = None

                complexity = expected_complexity(name, dataset)

                for size in sizes:
                    source = generator(size, seed)
                    expected = sorted(source)
                    times: list[int] = []

                    for _ in range(repeats):
                        data = source.copy()

                        start = perf_counter_ns()

                        result = algorithm(data)

                        end = perf_counter_ns()

                        times.append(end - start)

                        if result != expected:
                            raise RuntimeError(f"Ошибка сортировки: {name}")

                    elapsed = median(times) / 1_000_000

                    measured_growth: float | None = None
                    expected_growth: float | None = None

                    if (
                        previous_time is not None
                        and previous_time > 0
                        and previous_size is not None
                    ):
                        measured_growth = elapsed / previous_time

                        expected_growth = expected_work(
                            size, complexity
                        ) / expected_work(previous_size, complexity)

                    writer.writerow(
                        [
                            name,
                            dataset,
                            size,
                            repeats,
                            elapsed,
                            complexity,
                            measured_growth,
                            expected_growth,
                        ]
                    )

                    previous_time = elapsed
                    previous_size = size
