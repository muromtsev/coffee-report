from unittest.mock import patch, MagicMock

import pytest

from src.cli import parse_arguments, main_cli
from src.reports import get_report_class


class TestCLI:
    """Тесты для командной строки"""

    def test_parse_arguments_valid(self):
        """Тест парсинга валидных аргументов"""
        args = parse_arguments(['--files', 'file1.csv', 'file2.csv', '--report', 'median-coffee'])

        assert args.files == ['file1.csv', 'file2.csv']
        assert args.report == 'median-coffee'

    def test_parse_arguments_single_file(self):
        """Тест с одним файлом"""
        args = parse_arguments(['--files', 'file1.csv', '--report', 'median-coffee'])

        assert args.files == ['file1.csv']
        assert args.report == 'median-coffee'

    def test_parse_arguments_missing_files(self):
        """Тест отсутствия обязательного аргумента --files"""
        with pytest.raises(SystemExit):
            parse_arguments(['--report', 'median-coffee'])

    def test_parse_arguments_missing_report(self):
        """Тест отсутствия обязательного аргумента --report"""
        with pytest.raises(SystemExit):
            parse_arguments(['--files', 'file1.csv'])

    def test_parse_arguments_invalid_report(self):
        """Тест с невалидным значением report"""
        with pytest.raises(SystemExit):
            parse_arguments(['--files', 'file1.csv', '--report', 'invalid'])

    @patch('src.cli.read_multiple_files')
    @patch('src.cli.get_report_class')
    @patch('src.cli.print_report')
    def test_main_cli_success(self, mock_print, mock_get_report, mock_read):
        """Тест успешного выполнения main_cli"""

        mock_read.return_value = [{'student': 'Иван', 'coffee_spent': '500'}]

        mock_report_instance = MagicMock()
        mock_report_instance.generate_report.return_value = [{'student': 'Иван', 'median_coffee': 500.0}]

        mock_report_class = MagicMock(return_value=mock_report_instance)
        mock_get_report.return_value = mock_report_class

        main_cli(['--files', 'file1.csv', '--report', 'median-coffee'])

        mock_read.assert_called_once_with(['file1.csv'])
        mock_get_report.assert_called_once_with('median-coffee')
        mock_report_class.assert_called_once()
        mock_report_instance.generate_report.assert_called_once()
        mock_print.assert_called_once()

    @patch('src.cli.read_multiple_files')
    def test_main_cli_file_not_found(self, mock_read):
        """Тест обработки ошибки FileNotFoundError"""
        mock_read.side_effect = FileNotFoundError("Файл не найден")

        with pytest.raises(SystemExit) as exif:
            main_cli(['--files', 'nonexistent.csv', '--report', 'median-coffee'])

        assert exif.value.code == 1

    @patch('src.cli.read_multiple_files')
    def test_main_cli_empty_data(self, mock_read):
        """Тест с пустыми данными"""
        mock_read.return_value = []

        with patch('builtins.print') as mock_print:
            main_cli(['--files', 'file1.csv', '--report', 'median-coffee'])
            mock_print.assert_called_with("Нет данных")
