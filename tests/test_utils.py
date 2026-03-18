import sys
from io import StringIO

from src.utils import print_report


class TestUtils:
    """Тесты для утилит"""

    def test_print_report_with_data(self):
        """Тест вывода отчёта с данными"""
        data = [
            {'student': 'Иван Петров', 'median_coffee': 500.0},
            {'student': 'Мария Иванова', 'median_coffee': 300.5},
            {'student': 'Петр Сидоров', 'median_coffee': 450},
        ]

        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            print_report(data)
            output = captured_output.getvalue()

            assert 'Иван Петров' in output
            assert 'Мария Иванова' in output
            assert 'Петр Сидоров' in output
            assert '500' in output
            assert '300.5' in output
            assert '450' in output
            assert 'student' in output
            assert 'median_coffee' in output
        finally:
            sys.stdout = sys.__stdout__

    def test_print_report_empty(self):
        """Тест вывода пустого отчёта"""
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            print_report([])
            output = captured_output.getvalue()
            assert "Нет данных" in output
        finally:
            sys.stdout = sys.__stdout__

    def test_print_report_single_row(self):
        """Тест вывода с одной строкой"""
        data = [{'student': 'Иван Петров', 'median_coffee': 500.0}]

        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            print_report(data)
            output = captured_output.getvalue()

            assert 'Иван Петров' in output
            assert '500' in output
        finally:
            sys.stdout = sys.__stdout__