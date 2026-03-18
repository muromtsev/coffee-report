import argparse
import sys
from typing import Optional, List

from src.csv_readers import read_multiple_files
from src.reports import get_report_class
from src.utils import print_report


def parse_arguments(args: Optional[List[str]] = None):
    """
    Парсит аргументы командной строки.
    Args:
        args: Список аргументов (для тестирования)
    Returns:
        Объект с аргументами
    """
    parser = argparse.ArgumentParser(
        description="Генерация отчётов по данным о подготовке к экзаменам"
    )

    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='Список CSV файлов'
    )

    parser.add_argument(
        '--report',
        required=True,
        choices=['median-coffee'],
        help='Тип отчета'
    )

    return parser.parse_args(args)


def main_cli(args: Optional[List[str]] = None):
    """
    Основная функция CLI.
    Args:
        args: Список аргументов
    """
    try:
        parsed_args = parse_arguments(args)

        data = read_multiple_files(parsed_args.files)

        if not data:
            print("Нет данных")
            return

        report_class = get_report_class(parsed_args.report)
        report = report_class()

        report_data = report.generate_report(data)

        print_report(report_data)

    except (FileNotFoundError, RuntimeError, ValueError) as e:
        print(e, file=sys.stderr)
        sys.exit(1)

