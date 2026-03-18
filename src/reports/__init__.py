from typing import Type

from src.reports.base import BaseReport
from src.reports.median_coffee import MedianCoffee

_REPORTS = {
    'median-coffee': MedianCoffee,
}


def get_report_class(report_name: str) -> Type[BaseReport]:
    """
    Возвращает класс отчёта по его имени.
    Args:
        report_name: Имя отчёта
    Returns:
        Класс отчёта
    Raises:
        ValueError: Если отчёт с таким именем не найден
    """

    if report_name not in _REPORTS:
        available = ", ".join(_REPORTS.keys())
        raise ValueError(f"{report_name} не найден. Доступно: {available}")

    return _REPORTS[report_name]


__all__ = ['BaseReport', 'get_report_class']