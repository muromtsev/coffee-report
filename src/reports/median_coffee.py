from collections import defaultdict
from statistics import median
from typing import List, Dict, Any

from src.reports.base import BaseReport


class MedianCoffee(BaseReport):
    """Отчёт с медианными тратами на кофе по каждому студенту"""

    @property
    def name(self) -> str:
        return 'median_coffee'

    def generate_report(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Вычисляет медианные траты на кофе для каждого студента.
        Args:
            data: Список записей из CSV файлов
        Returns:
            Список словарей с ключами 'student' и 'median_coffee',
            отсортированный по убыванию median_coffee
        """

        student_spent = defaultdict(list)

        for row in data:
            student = row['student']

            try:
                coffee_spent = float(row['coffee_spent'])
            except (ValueError, KeyError):
                continue

            student_spent[student].append(coffee_spent)

        result = []

        for student, spent_list in student_spent.items():
            median_value = median(spent_list)
            result.append({
                'student': student,
                'median_coffee': median_value
            })

        result.sort(key=lambda x: x['median_coffee'], reverse=True)

        return result

