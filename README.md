# Fitness-check.app

## Описание:
Fitness-check.app - это веб-приложение для ведения своего личного дневника тренировок.

## Стек технологий:
-  **Язык и управление зависимостями:** Python 3.13, Poetry, python_dotenv
- **База данных:** MySQL, pymysql
- **Веб-интерфейс:** Streamlit
- **Тестирование и качество кода:** Pytest, pytest-cov, black, isort, flake8, mypy


## Установка
#### Клонируйте репозиторий:
```bash
git clone https://github.com/anton-pugachev-sigma/Fitness-check.app
```

#### Установите poetry:
```bash
pip install poetry
```

#### Установите все зависимости:
```bash
poetry install
```

## Настройка окружения и базы данных
#### Создание файла .env из .env.example

Создайте файл `.env` в корне проекта (по образцу `.env.example`) и укажите `password_my_sql = ваш_пароль`

 ```
 env -> password_my_sql
 ```
 
#### Создание таблицы для работы с веб-интерфейсом
```sql
CREATE DATABASE IF NOT EXISTS fitness_db;
USE fitness_db;
CREATE TABLE `workout_logs` (
   `id` int NOT NULL AUTO_INCREMENT,
   `day` date NOT NULL,
   `workout_type` varchar(30) NOT NULL,
   `weight` float DEFAULT NULL,
   `repeats` int DEFAULT NULL,
   `rest_time` int DEFAULT NULL,
   `score` tinyint DEFAULT NULL,
   PRIMARY KEY (`id`)
 ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
```


## Запуск веб-приложения
```bash
poetry run python -m streamlit run src/app.py
```

## Тестирование
#### Запуск всех тестов
```bash
poetry run pytest
```

#### Запуск тестов с отчетом о покрытии кода
```bash
poetry run pytest --cov=src --cov-report=html
```

## Отчет о покрытии тестами
Актуальные результаты о покрытии кода тестами: [Отчёт о покрытии тестами](coverage.txt)


#### Запуск форматеров
```bash
poetry run black .
poetry run isort .
```

#### Запуск линтеров
```bash
poetry run flake8 .
poetry run mypy .
```


## Документация
#### В пакете src содержатся модули:

```app.py``` - содержит функцию для активации веб-интерфейса приложения

```database.py``` - содержит функции для работы с базой данных

```get_project_root.py``` - содержит функцию для получения корня проекта

#### Примеры использования database.py (работы с базой данных)
```python
from src.database import (
    insert_workout,
    select_last_seven_workout,
    create_connection_fitness_db,
)

connection = create_connection_fitness_db() # создаём соединение с базой данных

is_insert = insert_workout(
        connection, "2026-11-21", "Силовая", 10, 15, 120, 10
    ) # вставляем данные о тренировке

seven_last_workout = select_last_seven_workout(connection)[0]

for workout in seven_last_workout:
    print(workout) # выводим данные о последних 7 тренировках
    
connection.close() # закрываем соединение с бд
```

#### Примеры использования app.py (веб-интерфейса):
```python
from src.app import create_web_interface 
create_web_interface() 
# Для вызова веб интерфейса используйте команду выше из раздела "Запуск веб-приложения"
```

## Глоссарий
- **БД** - база данных

