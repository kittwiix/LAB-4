# -*- coding: utf-8 -*-
"""Тесты параллельной версии генератора площадей."""
import pytest

from generators.parallel import (BenchmarkResult, partial_sum, run_benchmark,
                                 split_counts)
from generators.rectangles import rectangle_areas


def test_split_counts():
    assert split_counts(1000, 4) == [250, 250, 250, 250]


def test_split_uneven():
    parts = split_counts(10, 3)
    assert sum(parts) == 10
    assert max(parts) - min(parts) == 1


def test_partial_sum():
    expected = sum(rectangle_areas(100, seed=3))
    assert partial_sum((100, 3)) == expected


def test_benchmark_small():
    result = run_benchmark(4000, 2)
    assert isinstance(result, BenchmarkResult)
    assert result.total == 4000
    assert result.workers == 2
    assert result.checksum > 0
    assert result.sequential_time > 0
    assert result.parallel_time > 0
    assert result.speedup > 0
    assert 'ускорение' in str(result)


def test_benchmark_parts_match():
    result = run_benchmark(4000, 2)
    expected = sum(partial_sum(task) for task in
                   zip(split_counts(4000, 2), range(7, 9)))
    assert result.checksum == expected


def test_benchmark_bad_total():
    with pytest.raises(ValueError):
        run_benchmark(0, 2)


def test_benchmark_bad_workers():
    with pytest.raises(ValueError):
        run_benchmark(100, 0)


def test_benchmark_workers_more_than_total():
    with pytest.raises(ValueError):
        run_benchmark(2, 4)


def test_benchmark_bad_total_type():
    with pytest.raises(TypeError):
        run_benchmark(100.5, 2)
