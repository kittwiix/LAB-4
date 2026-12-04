# -*- coding: utf-8 -*-
"""Тесты поиска общих чётных чисел."""
import pytest

from generators.common import common_even


def test_simple():
    assert common_even('1 2 3 4 5', '2 4 6 8') == [2, 4]


def test_no_common():
    assert common_even('1 3 5', '2 4 6') == []


def test_only_even():
    assert common_even('2 4 6', '4 6 8') == [4, 6]


def test_duplicates_removed():
    assert common_even('2 2 4 4', '2 4 4') == [2, 4]


def test_negative_numbers():
    assert common_even('-4 -2 0 2', '-4 0 4') == [-4, 0]


def test_zero_is_even():
    assert common_even('0 1 2', '0 2 3') == [0, 2]


def test_order_sorted():
    assert common_even('10 2 8', '8 10 2') == [2, 8, 10]


def test_bad_token():
    with pytest.raises(ValueError):
        common_even('1 2 abc', '2 3')


def test_empty_string():
    with pytest.raises(ValueError):
        common_even('', '1 2')


def test_empty_second():
    with pytest.raises(ValueError):
        common_even('1 2', '   ')


def test_not_string():
    with pytest.raises(TypeError):
        common_even([1, 2], '1 2')


def test_float_token():
    with pytest.raises(ValueError):
        common_even('1 2.5', '1 2')
