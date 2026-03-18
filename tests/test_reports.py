import pytest

from src.reports import MedianCoffee, get_report_class


class TestMedianCoffee:
    """Тесты для отчёта о медианных тратах на кофе"""

    def test_median_coffee_basic(self):
        """Тест базовой функциональности отчёта"""
        data = [
            {'student': 'Иван Петров', 'coffee_spent': '500'},
            {'student': 'Иван Петров', 'coffee_spent': '600'},
            {'student': 'Иван Петров', 'coffee_spent': '700'},
            {'student': 'Мария Иванова', 'coffee_spent': '300'},
            {'student': 'Мария Иванова', 'coffee_spent': '400'},
        ]

        report = MedianCoffee()
        result = report.generate_report(data)

        assert len(result) == 2
        assert result[0]['student'] == 'Иван Петров'
        assert result[0]['median_coffee'] == 600.0
        assert result[1]['student'] == 'Мария Иванова'
        assert result[1]['median_coffee'] == 350.0

    def test_median_coffee_empty_data(self):
        """Тест отчёта с пустыми данными"""
        report = MedianCoffee()
        result = report.generate_report([])
        assert result == []

    def test_median_coffee_multiple_students_sorting(self):
        """Тест сортировки по убыванию"""
        data = [
            {'student': 'Студент А', 'coffee_spent': '100'},
            {'student': 'Студент Б', 'coffee_spent': '500'},
            {'student': 'Студент В', 'coffee_spent': '300'},
        ]

        report = MedianCoffee()
        result = report.generate_report(data)

        assert len(result) == 3
        assert result[0]['student'] == 'Студент Б'
        assert result[1]['student'] == 'Студент В'
        assert result[2]['student'] == 'Студент А'

    def test_median_coffee_invalid_data(self):
        """Тест обработки некорректных данных"""
        data = [
            {'student': 'Иван Петров', 'coffee_spent': '500'},
            {'student': 'Иван Петров', 'coffee_spent': 'invalid'},
            {'student': 'Иван Петров', 'coffee_spent': '600'},
            {'student': 'Мария Иванова'},
            {'student': 'Петр Сидоров', 'coffee_spent': ''},
        ]

        report = MedianCoffee()
        result = report.generate_report(data)

        assert len(result) == 1
        assert result[0]['student'] == 'Иван Петров'
        assert result[0]['median_coffee'] == 550.0

    def test_median_coffee_name_property(self):
        """Тест свойства name"""
        report = MedianCoffee()
        assert report.name == "median_coffee"


class TestReportFactory:
    """Тесты для фабрики отчётов"""

    def test_get_report_class_valid(self):
        """Тест получения существующего класса отчёта"""
        report_class = get_report_class('median-coffee')
        assert report_class == MedianCoffee

    def test_get_report_class_invalid(self):
        """Тест получения несуществующего отчёта"""
        with pytest.raises(ValueError) as exif:
            get_report_class('nonexistent-report')
        assert "не найден" in str(exif.value)
        assert "median-coffee" in str(exif.value)

    def test_get_report_class_empty(self):
        """Тест с пустым именем"""
        with pytest.raises(ValueError):
            get_report_class('')