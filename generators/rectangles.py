# -*- coding: utf-8 -*-
"""Задача 1: генератор площадей прямоугольников."""
import random

from generators.checks import check_count

LENGTH_MIN = 200
LENGTH_MAX = 10_000
WIDTH_MIN = 500
WIDTH_MAX = 100_000


def rectangle_areas(count=100, seed=None):
    """Генерирую площади прямоугольников: длина от 200 до 10 000, ширина от 500 до 100 000."""
    check_count(count)
    rng = random.Random(seed) if seed is not None else random
    for _ in range(count):
        length = rng.randint(LENGTH_MIN, LENGTH_MAX)
        width = rng.randint(WIDTH_MIN, WIDTH_MAX)
        yield length * width
