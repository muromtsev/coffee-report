import os
import tempfile

import pytest

from src.csv_readers import read_csv_file, read_multiple_files


class TestCSVReaders:
    """Тесты для функций чтения CSV файлов"""

    def test_read_csv_file_valid(self):
        """Тест чтения валидного CSV файла"""

        content = """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
        Иван Петров,2024-06-01,500,6.5,8,норм,Математика
        Иван Петров,2024-06-02,600,5.0,9,устал,Математика
        Мария Иванова,2024-06-01,300,8.0,4,отл,Физика"""

        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name

        try:
            data = read_csv_file(temp_file)
            assert len(data) == 3
            assert data[0]['student'] == 'Иван Петров'
            assert data[0]['coffee_spent'] == '500'
            assert data[0]['sleep_hours'] == '6.5'
            assert data[1]['student'] == 'Иван Петров'
            assert data[1]['coffee_spent'] == '600'
            assert data[2]['student'] == 'Мария Иванова'
            assert data[2]['coffee_spent'] == '300'
        finally:
            os.unlink(temp_file)

    def test_read_csv_file_not_found(self):
        """Тест обработки несуществующего файла"""
        with pytest.raises(FileNotFoundError) as exif:
            read_csv_file("file.csv")
        assert "Файл не найден" in str(exif.value)


class TestReadMultipleFiles:
    """Тесты для чтения нескольких файлов"""

    def test_read_multiple_files_valid(self):
        """Тест чтения нескольких валидных файлов"""
        content1 = """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
        Иван Петров,2024-06-01,500,6.5,8,норм,Математика"""

        content2 = """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
        Мария Иванова,2024-06-01,300,8.0,4,отл,Физика"""

        files = []
        try:
            for i, content in enumerate([content1, content2]):
                with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
                    f.write(content)
                    files.append(f.name)

            data = read_multiple_files(files)
            assert len(data) == 2
            assert data[0]['student'] == 'Иван Петров'
            assert data[1]['student'] == 'Мария Иванова'
        finally:
            for f in files:
                os.unlink(f)

    def test_read_multiple_files_with_one_missing(self):
        """Тест чтения нескольких файлов, когда один отсутствует"""
        content = """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
        Иван Петров,2024-06-01,500,6.5,8,норм,Математика"""

        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
            f.write(content)
            existing_file = f.name

        try:
            data = read_multiple_files([existing_file, "nonexistent_file.csv"])
            assert len(data) == 1
            assert data[0]['student'] == 'Иван Петров'
            assert data[0]['coffee_spent'] == '500'
        finally:
            os.unlink(existing_file)

    def test_read_multiple_files_all_missing(self):
        """Тест чтения нескольких файлов, когда все отсутствуют"""
        with pytest.raises(RuntimeError) as exif:
            read_multiple_files(["nonexistent1.csv", "nonexistent2.csv"])
        assert "Не удалось загрузить данные" in str(exif.value)

    def test_read_multiple_files_empty_list(self):
        """Тест чтения пустого списка файлов"""
        data = read_multiple_files([])
        assert data == []