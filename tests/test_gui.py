# -*- coding: utf-8 -*-
"""Тесты графического интерфейса на PySide6."""
from generators.gui import MainWindow
from generators.note_lists import NOTES


def test_main_window_has_four_tabs(qt_app):
    window = MainWindow()
    assert window.tabs.count() == 4
    titles = [window.tabs.tabText(index) for index in range(4)]
    assert titles == [
        'Задача 1: прямоугольники',
        'Задача 2: списки нот',
        'Задача 3: общие числа',
        'Параллельный замер',
    ]
    window.close()


def test_rectangles_tab_generates(qt_app):
    window = MainWindow()
    window.rectangles_tab.count_spin.setValue(5)
    window.rectangles_tab.generate_button.click()
    lines = window.rectangles_tab.output.toPlainText().splitlines()
    assert len(lines) == 5
    assert all(line.isdigit() for line in lines)
    window.close()


def test_note_lists_tab_builds_matrix(qt_app):
    window = MainWindow()
    window.notes_tab.generate_button.click()
    rows = window.notes_tab.output.toPlainText().splitlines()
    assert len(rows) == 10
    assert all(len(row.split()) == 10 for row in rows)
    assert all(note in NOTES for row in rows for note in row.split())
    window.close()


def test_common_tab_finds_numbers(qt_app):
    window = MainWindow()
    window.common_tab.check_button.click()
    assert window.common_tab.output.toPlainText() == '2\n4\n8\n10\n16'
    assert window.common_tab.status.text() == 'Общих чётных чисел: 5'
    window.close()


def test_benchmark_tab_runs(qt_app):
    window = MainWindow()
    window.benchmark_tab.count_spin.setValue(10_000)
    window.benchmark_tab.workers_spin.setValue(2)
    window.benchmark_tab.run_button.click()
    assert 'ускорение' in window.benchmark_tab.output.toPlainText()
    window.close()
