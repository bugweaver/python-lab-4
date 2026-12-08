import csv
from pathlib import Path

import pytest

from algoritms.benchmark import run_benchmark


def test_benchmark_report(tmp_path: Path) -> None:
    output = tmp_path / "benchmark.csv"

    run_benchmark(
        output=output,
        sizes=(10, 20),
        repeats=5,
    )

    assert output.exists()

    with output.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 20

    for row in rows:
        assert float(row["median_ms"]) >= 0
        assert int(row["repeats"]) == 5


def test_invalid_repeats() -> None:
    with pytest.raises(ValueError):
        run_benchmark(repeats=1)


def test_invalid_size() -> None:
    with pytest.raises(ValueError):
        run_benchmark(sizes=(-1,))
