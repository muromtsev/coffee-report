from typing import List, Dict

from tabulate import tabulate


def print_report(data: List[Dict[str, str]]):
    """
    Выводит отчёт в виде таблицы.
    Args:
        data: Данные для отображения
    """

    if not data:
        print("Нет данных")
        return

    headers = list(data[0].keys())

    table_data = []
    for row in data:
        table_row = []
        for header in headers:
            value = row[header]
            if isinstance(value, float):
                if value.is_integer():
                    table_row.append(str(int(value)))
                else:
                    table_row.append(str(value))
            else:
                table_row.append(str(value))
        table_data.append(table_row)

    print(tabulate(table_data, headers=headers, tablefmt="grid"))