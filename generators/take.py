# -*- coding: utf-8 -*-
"""Вспомогательная функция для первых значений генератора."""
from generators.checks import check_count


def take(generator, count):
    """Беру первые count значений генератора через next."""
    check_count(count)
    result = []
    for _ in range(count):
        try:
            result.append(next(generator))
        except StopIteration:
            break
    return result
