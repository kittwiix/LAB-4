# -*- coding: utf-8 -*-
"""Пакет generators: три задания лабораторной работы № 4, вариант 8."""
from generators.checks import check_count, check_int
from generators.common import common_even
from generators.note_lists import NOTES, build_matrix, note_lists
from generators.parallel import BenchmarkResult, run_benchmark
from generators.rectangles import LENGTH_MAX, LENGTH_MIN, WIDTH_MAX, WIDTH_MIN, rectangle_areas
from generators.take import take

__all__ = [
    'BenchmarkResult',
    'LENGTH_MAX',
    'LENGTH_MIN',
    'NOTES',
    'WIDTH_MAX',
    'WIDTH_MIN',
    'build_matrix',
    'check_count',
    'check_int',
    'common_even',
    'note_lists',
    'rectangle_areas',
    'run_benchmark',
    'take',
]
