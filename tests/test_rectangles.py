# -*- coding: utf-8 -*-
"""Тесты генератора площадей прямоугольников."""
import math

import pytest

from generators.rectangles import (LENGTH_MAX, LENGTH_MIN, WIDTH_MAX, WIDTH_MIN,
                                   rectangle_areas)


def test_count():
    assert len(list(rectangle_areas(100))) == 100


def test_values_in_range():
    low = LENGTH_MIN * WIDTH_MIN
    high = LENGTH_MAX * WIDTH_MAX
    assert all(low <= area <= high for area in rectangle_areas(1000))


def test_seed_repeats():
    first = list(rectangle_areas(20, seed=5))
    second = list(rectangle_areas(20, seed=5))
    assert first == second


def test_different_seeds():
    assert list(rectangle_areas(20, seed=1)) != list(rectangle_areas(20, seed=2))


def test_default_count_is_hundred():
    assert len(list(rectangle_areas())) == 100


def test_zero_count():
    with pytest.raises(ValueError):
        next(rectangle_areas(0))


def test_negative_count():
    with pytest.raises(ValueError):
        next(rectangle_areas(-10))


def test_float_count():
    with pytest.raises(TypeError):
        next(rectangle_areas(2.5))


def test_bool_count():
    with pytest.raises(TypeError):
        next(rectangle_areas(True))


def test_area_is_integer():
    assert all(isinstance(area, int) for area in rectangle_areas(50))
    assert all(math.isfinite(area) for area in rectangle_areas(50))
