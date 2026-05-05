# Python-for-Data-Science_lab4

## Опис
У цій лабораторній роботі піднімається MySQL 8.0 у Docker, автоматично створюється база даних та таблиця `titanic`, завантажується датасет `titanic.csv`, після чого Python-скрипт зчитує дані з бази та виводить їх у вигляді pandas.DataFrame.

## Структура проєкту
- docker-compose.yml
- init.sql
- titanic.csv
- main.py
- requirements.txt

## Використані інструменти
- Python 3
- MySQL 8.0
- Docker Compose
- pandas
- sqlalchemy
- mysql-connector-python

## Запуск

### 1. Підняти базу даних
```bash
docker compose up -d