# -*- coding: utf-8 -*-
"""Уровень Well-done: параллельная версия генератора площадей."""
import os
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass

from generators.checks import check_count, check_int
from generators.rectangles import rectangle_areas


@dataclass
class BenchmarkResult:
    """Результат замера: сумма площадей, времена и ускорение."""

    total: int
    workers: int
    checksum: int
    sequential_time: float
    parallel_time: float
    speedup: float

    def __str__(self):
        """Строка с результатами замера для печати."""
        return (f'прямоугольников: {self.total}, сумма площадей: {self.checksum}; '
                f'последовательно: {self.sequential_time:.2f} с, '
                f'параллельно: {self.parallel_time:.2f} с, '
                f'ускорение: {self.speedup:.2f}')


def split_counts(total, workers):
    """Делю общее количество на workers почти равных частей."""
    check_count(total, 'общее количество')
    check_count(workers, 'число процессов')
    if workers > total:
        raise ValueError('число процессов не может быть больше количества прямоугольников')
    base, extra = divmod(total, workers)
    return [base + (1 if i < extra else 0) for i in range(workers)]


def partial_sum(task):
    """Считаю сумму площадей для одной пачки прямоугольников."""
    count, seed = task
    check_count(count, 'количество в пачке')
    check_int(seed, 'начальное значение')
    return sum(rectangle_areas(count, seed))


def run_benchmark(total=4_000_000, workers=None):
    """Сравниваю последовательную и параллельную обработку по времени."""
    if workers is None:
        workers = os.cpu_count() or 1
    parts = split_counts(total, workers)
    tasks = list(zip(parts, range(7, 7 + workers)))

    started = time.perf_counter()
    sequential = sum(partial_sum(task) for task in tasks)
    sequential_time = time.perf_counter() - started

    started = time.perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        parallel = sum(pool.map(partial_sum, tasks))
    parallel_time = time.perf_counter() - started

    speedup = sequential_time / parallel_time if parallel_time > 0 else 0.0
    return BenchmarkResult(total, workers, sequential, sequential_time,
                           parallel_time, speedup)
