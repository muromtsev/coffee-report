from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReport(ABC):
    """Базовый класс для всех отчётов"""

    @property
    @abstractmethod
    def name(self) -> str:
        """Имя отчёта"""
        pass

    @abstractmethod
    def generate_report(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Генерирует отчёт на основе данных из CSV.
        Args:
            data: Список словарей с данными из CSV файлов
        Returns:
            Список словарей с результатами отчёта
        """
        pass


