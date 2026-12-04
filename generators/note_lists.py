# -*- coding: utf-8 -*-
"""Задача 2: генератор списков нот."""
import random

from generators.checks import check_count, check_int

NOTES = ['до', 'ре', 'ми', 'фа', 'соль', 'ля', 'си']


def note_lists(n, a=1, b=7, seed=None):
    """Генерирую бесконечные списки длиной n из случайных нот; a и b задают границы выбора."""
    check_count(n, 'длина списка')
    check_int(a, 'нижняя граница')
    check_int(b, 'верхняя граница')
    if a < 1 or b > len(NOTES) or a > b:
        raise ValueError('границы должны быть от 1 до 7 и a <= b')
    rng = random.Random(seed) if seed is not None else random
    while True:
        yield [rng.choice(NOTES[a - 1:b]) for _ in range(n)]


def build_matrix(size=10, n=10, seed=None):
    """Собираю матрицу size×size из списков нот с помощью генератора списков."""
    check_count(size, 'размер матрицы')
    generator = note_lists(n, seed=seed)
    return [next(generator) for _ in range(size)]
