import csv
import os
from typing import List, Any, Dict


def read_csv_file(file_path: str) -> List[Dict[str, Any]]:
    """
    Читает CSV файл и возвращает список словарей.
    Args:
        file_path: Путь к CSV файлу
    Returns:
        Список словарей с данными из файла
    Raises:
        FileNotFoundError: Если файл не существует
        csv.Error: Если файл имеет некорректный формат
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Файл не найден: {file_path}")

    data = []
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for row in reader:
            cleaned_row = {k.strip(): v.strip() if v else '' for k, v in row.items()}
            data.append(cleaned_row)

    return data


def read_multiple_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    """
    Читает несколько CSV файлов и объединяет данные.
    Args:
        file_paths: Список путей к CSV файлам
    Returns:
        Объединённый список данных из всех файлов
    Raises:
        RuntimeError: Если не удалось загрузить ни одного файла
    """
    all_data = []
    errors = []
    successful_files = 0

    for file_path in file_paths:
        try:
            print(f"Чтение файла: {file_path}")
            file_data = read_csv_file(file_path)
            if file_data:
                print(f"Загружено {len(file_data)} записей из {file_path}")
                all_data.extend(file_data)
                successful_files += 1
            else:
                print(f"[INFO]: файл {file_path} не содержит данных")
        except FileNotFoundError as e:
            errors.append(str(e))
            print(f"[INFO]: {e}")
        except csv.Error as e:
            errors.append(f"Ошибка формата CSV в файле {file_path}: {e}")
            print(f"[INFO]: ошибка в файле {file_path}")
        except Exception as e:
            errors.append(f"Неожиданная ошибка при чтении {file_path}: {e}")
            print(f"[INFO]: ошибка при чтении {file_path}")

    # Если не загружено ни одного файла и были ошибки - выбрасываем исключение
    if successful_files == 0 and errors:
        error_msg = "\n".join(errors)
        raise RuntimeError(f"Не удалось загрузить данные:\n{error_msg}")

    # Если были ошибки, но хотя бы один файл загружен - показываем предупреждение
    if errors:
        print(f"Предупреждение! Некоторые файлы не были загружены:\n" + "\n".join(errors))

    print(f"Всего загружено записей: {len(all_data)} из {successful_files} файлов")
    return all_data

