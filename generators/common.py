# -*- coding: utf-8 -*-
"""Задача 3: общие чётные числа из двух списков."""


def _to_set(text, name):
    """Превращаю строку чисел в множество и проверяю, что числа целые."""
    if not isinstance(text, str):
        raise TypeError(f'{name} нужно передать строкой')
    tokens = text.split()
    if not tokens:
        raise ValueError(f'{name} не может быть пустым')
    try:
        return {int(token) for token in tokens}
    except ValueError:
        raise ValueError(f'в {name} должны быть только целые числа')


def common_even(first, second):
    """Оставляю общие чётные числа: пересекаю множества и фильтрую через filter."""
    left = _to_set(first, 'первый список')
    right = _to_set(second, 'второй список')
    common = left & right
    result = list(filter(lambda number: number % 2 == 0, common))
    return sorted(result)
