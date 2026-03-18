# Coffee Report

Скрипт для генерации отчета о потреблении кофе

## Установка

```bash
git clone https://github.com/muromtsev/coffee-report
cd coffee-report
python -m venv venv
source venv/bin/activate  # или venv\Scripts\activate на Windows
pip install -r requirements.txt

# запуск 
python main.py --files math.csv physics.csv programming.csv --report median-coffee
```

## Пример вывода

<img src="example.jpg" alt="Альтернативный текст"/>

## Тестирование

```bash
pytest tests/ -v
# с отчётом о покрытии
pytest tests/ --cov=src --cov-report=term-missing
```