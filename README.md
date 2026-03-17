# Software Maintenance Lab

Учебный проект для практической работы по сопровождению ПО.

## Установка

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Запуск тестов

```bash
python -m pytest tests/ -v
```

## Структура проекта

```
app/
  calculator.py      — математические операции
  text_processor.py  — обработка текста
tests/
  test_calculator.py
  test_text_processor.py
```
