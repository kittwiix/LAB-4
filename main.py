# -*- coding: utf-8 -*-
"""ЛР №4, вариант 8. Генераторы и встроенные функции Python."""
import argparse
import math

from generators.common import common_even
from generators.note_lists import build_matrix
from generators.parallel import run_benchmark
from generators.rectangles import rectangle_areas
from generators.take import take

MENU = """
--- Генераторы и встроенные функции: вариант 8 ---
1 - Задача 1: площади прямоугольников
2 - Задача 2: матрица 10x10 из списков нот
3 - Задача 3: общие чётные числа
4 - Параллельный замер (Well-done)
0 - Выход
"""

SAMPLE_FIRST = '2 4 6 8 10 12 14 16'
SAMPLE_SECOND = '1 2 4 8 10 20 24 16'


def read_int(prompt, default=None, minimum=None):
    """Читаю целое число; запятую принимаю как десятичный разделитель."""
    while True:
        text = input(prompt).strip().replace(',', '.')
        if not text and default is not None:
            return default
        try:
            value = float(text)
        except ValueError:
            print('Ошибка: нужно целое число')
            continue
        if not math.isfinite(value) or value != int(value):
            print('Ошибка: нужно целое число')
            continue
        value = int(value)
        if minimum is not None and value < minimum:
            print(f'Ошибка: число должно быть не меньше {minimum}')
            continue
        return value


def print_numbers(numbers, per_line=10):
    """Вывожу числа по несколько в строке, чтобы экран не растягивался."""
    for start in range(0, len(numbers), per_line):
        print(' '.join(str(number) for number in numbers[start:start + per_line]))


def show_rectangles():
    """Показываю площади прямоугольников из генератора."""
    count = read_int('Сколько площадей вывести (Enter - 100): ', 100, 1)
    areas = take(rectangle_areas(count), count)
    print(f'Первые {count} площадей:')
    print_numbers(areas)


def show_matrix():
    """Собираю матрицу 10x10 из списков нот и вывожу её."""
    size = read_int('Размер матрицы (Enter - 10): ', 10, 1)
    length = read_int('Длина каждого списка (Enter - 10): ', 10, 1)
    matrix = build_matrix(size, length)
    print('Матрица из списков нот:')
    for row in matrix:
        print(' '.join(row))


def show_common():
    """Спрашиваю два списка и вывожу общие чётные числа."""
    first = input('Первый список чисел: ').strip()
    second = input('Второй список чисел: ').strip()
    try:
        result = common_even(first, second)
    except (TypeError, ValueError) as error:
        print('Ошибка:', error)
        return
    print('Общие чётные числа:')
    print(' '.join(str(number) for number in result) if result else 'нет')
    print(f'Всего чисел: {len(result)}')


def show_benchmark():
    """Запускаю замер последовательной и параллельной версии."""
    total = read_int('Сколько прямоугольников (Enter - 4000000): ', 4_000_000, 1)
    workers = read_int('Сколько процессов (Enter - 4): ', 4, 1)
    print('Считаю, это может занять несколько секунд...')
    try:
        result = run_benchmark(total, workers)
    except (TypeError, ValueError) as error:
        print('Ошибка:', error)
        return
    print(result)


def run_console():
    """Главный цикл консольного меню."""
    while True:
        print(MENU)
        choice = input('Выберите пункт: ').strip()
        if choice == '0':
            print('Выход')
            break
        if choice == '1':
            show_rectangles()
        elif choice == '2':
            show_matrix()
        elif choice == '3':
            show_common()
        elif choice == '4':
            show_benchmark()
        else:
            print('Нет такого пункта меню')


def run_demo():
    """Показываю готовые примеры без ввода — этот режим запускается в Docker."""
    print('Задача 1. Первые 100 площадей прямоугольников:')
    print_numbers(take(rectangle_areas(100), 100))
    print()
    print('Задача 2. Матрица 10x10 из списков нот:')
    for row in build_matrix(10, 10):
        print(' '.join(row))
    print()
    print('Задача 3. Общие чётные числа:')
    result = common_even(SAMPLE_FIRST, SAMPLE_SECOND)
    print(' '.join(str(number) for number in result))
    print(f'Всего чисел: {len(result)}')
    print()
    print('Параллельный замер:')
    print(run_benchmark(4_000_000, 4))


def main():
    """Выбираю режим запуска по аргументам командной строки."""
    parser = argparse.ArgumentParser(description='ЛР №4: генераторы Python')
    parser.add_argument('--console', action='store_true', help='консольное меню')
    parser.add_argument('--demo', action='store_true', help='примеры без ввода')
    args = parser.parse_args()
    if args.demo:
        run_demo()
    elif args.console:
        run_console()
    else:
        from generators.gui import run_gui
        run_gui()


if __name__ == '__main__':
    main()
