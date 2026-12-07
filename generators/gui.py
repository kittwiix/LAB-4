# -*- coding: utf-8 -*-
"""Графический интерфейс на PySide6: четыре вкладки с заданиями ЛР № 4."""
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QMainWindow,
                               QMessageBox, QPlainTextEdit, QPushButton,
                               QSpinBox, QTabWidget, QVBoxLayout, QWidget)

from generators.common import common_even
from generators.note_lists import build_matrix
from generators.parallel import run_benchmark
from generators.rectangles import rectangle_areas
from generators.take import take

SAMPLE_FIRST = '2 4 6 8 10 12 14 16'
SAMPLE_SECOND = '1 2 4 8 10 20 24 16'


class RectanglesTab(QWidget):
    """Вкладка задачи 1: показываю площади прямоугольников из генератора."""

    def __init__(self):
        """Собираю вкладку площадей прямоугольников: поля ввода и таблицу результатов."""
        super().__init__()
        self.count_spin = QSpinBox()
        # по заданию выводим ровно пять значений, больше не разрешаю
        self.count_spin.setRange(1, 5)
        self.count_spin.setValue(5)

        self.generate_button = QPushButton('Сгенерировать')
        self.generate_button.clicked.connect(self.generate)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)

        row = QHBoxLayout()
        row.addWidget(QLabel('Сколько площадей:'))
        row.addWidget(self.count_spin)
        row.addWidget(self.generate_button)
        row.addStretch()

        layout = QVBoxLayout(self)
        layout.addLayout(row)
        layout.addWidget(self.output)

    def generate(self):
        """Беру площади из генератора и вывожу каждую с новой строки."""
        count = self.count_spin.value()
        areas = take(rectangle_areas(count), count)
        self.output.setPlainText('\n'.join(str(area) for area in areas))


class NoteListsTab(QWidget):
    """Вкладка задачи 2: собираю матрицу 10x10 из списков нот."""

    def __init__(self):
        """Собираю вкладку с генератором списков нот."""
        super().__init__()
        self.length_spin = QSpinBox()
        self.length_spin.setRange(1, 20)
        self.length_spin.setValue(10)

        self.generate_button = QPushButton('Собрать матрицу')
        self.generate_button.clicked.connect(self.generate)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)

        row = QHBoxLayout()
        row.addWidget(QLabel('Длина списка:'))
        row.addWidget(self.length_spin)
        row.addWidget(self.generate_button)
        row.addStretch()

        layout = QVBoxLayout(self)
        layout.addLayout(row)
        layout.addWidget(self.output)

    def generate(self):
        """Строю матрицу 10x10 и вывожу каждую строку отдельно."""
        matrix = build_matrix(10, self.length_spin.value())
        self.output.setPlainText('\n'.join(' '.join(row) for row in matrix))


class CommonTab(QWidget):
    """Вкладка задачи 3: ищу общие чётные числа в двух списках."""

    def __init__(self):
        """Собираю вкладку с общими чётными числами из двух списков."""
        super().__init__()
        self.first_edit = QPlainTextEdit()
        self.first_edit.setPlainText(SAMPLE_FIRST)
        self.first_edit.setMaximumHeight(70)

        self.second_edit = QPlainTextEdit()
        self.second_edit.setPlainText(SAMPLE_SECOND)
        self.second_edit.setMaximumHeight(70)

        self.check_button = QPushButton('Найти общие чётные')
        self.check_button.clicked.connect(self.check)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.status = QLabel('Введите два списка целых чисел')

        row = QHBoxLayout()
        row.addWidget(self.check_button)
        row.addWidget(self.status)
        row.addStretch()

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel('Первый список:'))
        layout.addWidget(self.first_edit)
        layout.addWidget(QLabel('Второй список:'))
        layout.addWidget(self.second_edit)
        layout.addLayout(row)
        layout.addWidget(self.output)

    def check(self):
        """Показываю общие чётные числа и их количество."""
        try:
            result = common_even(self.first_edit.toPlainText(),
                                 self.second_edit.toPlainText())
        except (TypeError, ValueError) as error:
            QMessageBox.warning(self, 'Ошибка', str(error))
            self.status.setText('Ошибка')
            return
        self.output.setPlainText('\n'.join(str(number) for number in result))
        self.status.setText(f'Общих чётных чисел: {len(result)}')


class BenchmarkTab(QWidget):
    """Вкладка Well-done: сравниваю последовательную и параллельную версии."""

    def __init__(self):
        """Собираю вкладку замера скорости последовательного и параллельного вариантов."""
        super().__init__()
        self.count_spin = QSpinBox()
        self.count_spin.setRange(10_000, 8_000_000)
        self.count_spin.setSingleStep(100_000)
        self.count_spin.setValue(4_000_000)

        self.workers_spin = QSpinBox()
        self.workers_spin.setRange(1, 16)
        self.workers_spin.setValue(4)

        self.run_button = QPushButton('Запустить замер')
        self.run_button.clicked.connect(self.run)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.status = QLabel('Замер занимает несколько секунд')

        row = QHBoxLayout()
        row.addWidget(QLabel('Прямоугольников:'))
        row.addWidget(self.count_spin)
        row.addWidget(QLabel('Процессов:'))
        row.addWidget(self.workers_spin)
        row.addWidget(self.run_button)
        row.addStretch()

        layout = QVBoxLayout(self)
        layout.addLayout(row)
        layout.addWidget(self.output)
        layout.addWidget(self.status)

    def run(self):
        """Запускаю замер и показываю времена и ускорение."""
        self.run_button.setEnabled(False)
        self.status.setText('Считаю, подождите...')
        QApplication.processEvents()
        try:
            result = run_benchmark(self.count_spin.value(), self.workers_spin.value())
        except (TypeError, ValueError) as error:
            QMessageBox.warning(self, 'Ошибка', str(error))
            self.status.setText('Ошибка')
        else:
            self.output.setPlainText(str(result))
            self.status.setText('Готово')
        finally:
            self.run_button.setEnabled(True)


class MainWindow(QMainWindow):
    """Главное окно: собираю четыре вкладки в QTabWidget."""

    def __init__(self):
        """Собираю главное окно из четырёх вкладок и показываю его."""
        super().__init__()
        self.setWindowTitle('Лабораторная работа № 4 — генераторы Python')
        self.resize(760, 560)

        self.tabs = QTabWidget()
        self.rectangles_tab = RectanglesTab()
        self.notes_tab = NoteListsTab()
        self.common_tab = CommonTab()
        self.benchmark_tab = BenchmarkTab()

        self.tabs.addTab(self.rectangles_tab, 'Задача 1: прямоугольники')
        self.tabs.addTab(self.notes_tab, 'Задача 2: списки нот')
        self.tabs.addTab(self.common_tab, 'Задача 3: общие числа')
        self.tabs.addTab(self.benchmark_tab, 'Параллельный замер')
        self.setCentralWidget(self.tabs)


def run_gui():
    """Создаю приложение и показываю главное окно."""
    app = QApplication.instance() or QApplication([])
    window = MainWindow()
    window.show()
    return app.exec()
