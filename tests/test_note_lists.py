# -*- coding: utf-8 -*-
"""Тесты генератора списков нот и матрицы 10x10."""
import pytest

from generators.note_lists import NOTES, build_matrix, note_lists


def test_list_length():
    generator = note_lists(5)
    for _ in range(3):
        assert len(next(generator)) == 5


def test_notes_are_known():
    generator = note_lists(8)
    for _ in range(5):
        assert all(note in NOTES for note in next(generator))


def test_bounds_limit_notes():
    generator = note_lists(20, a=2, b=3, seed=1)
    allowed = set(NOTES[1:3])
    for _ in range(5):
        assert set(next(generator)) <= allowed


def test_seed_repeats():
    first = next(note_lists(10, seed=7))
    second = next(note_lists(10, seed=7))
    assert first == second


def test_build_matrix_shape():
    matrix = build_matrix(10, 10, seed=1)
    assert len(matrix) == 10
    assert all(len(row) == 10 for row in matrix)


def test_build_matrix_notes():
    matrix = build_matrix(3, 4, seed=2)
    assert all(note in NOTES for row in matrix for note in row)


def test_build_matrix_seed():
    assert build_matrix(5, 5, seed=3) == build_matrix(5, 5, seed=3)


def test_zero_length():
    with pytest.raises(ValueError):
        next(note_lists(0))


def test_negative_length():
    with pytest.raises(ValueError):
        next(note_lists(-1))


def test_wrong_length_type():
    with pytest.raises(TypeError):
        next(note_lists(2.5))


def test_bad_lower_bound():
    with pytest.raises(ValueError):
        next(note_lists(3, a=0))


def test_bad_upper_bound():
    with pytest.raises(ValueError):
        next(note_lists(3, b=8))


def test_bounds_order():
    with pytest.raises(ValueError):
        next(note_lists(3, a=5, b=2))


def test_bad_bound_type():
    with pytest.raises(TypeError):
        next(note_lists(3, a=1.5))


def test_build_matrix_zero_size():
    with pytest.raises(ValueError):
        build_matrix(0, 5)
