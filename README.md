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
* **Вариант 1 (быстрый):**
```bash
pip install poetry
```
* **Вариант 2 (рекомендуемый):** установите изолированно по [инструкции с официального сайта](https://python-poetry.org).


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

| Модуль                    | Назначение                                                       |
|:--------------------------|:-----------------------------------------------------------------|
| **`app.py`**              | Активация веб-интерфейса приложения                              |
| **`database.py`**         | Работа с базой данных                                            |
| **`get_project_root.py`** | Определение корня проекта                                        |
| **`workout.py`**          | ООП-модели тренировок, валидация данных и расчёт следующего веса |

#### Примеры использования database.py (работы с базой данных)
```python
import datetime
from src.database import (
    insert_workout,
    select_last_seven_workout,
    create_connection_fitness_db,
)

connection = create_connection_fitness_db() # создаём соединение с базой данных

is_insert = insert_workout(
        connection, datetime.date(2026, 11, 21), "Силовая", 10.0, 15, 120, 10
    ) # вставляем данные о тренировке

seven_last_workout = select_last_seven_workout(connection)[0]

for workout in seven_last_workout:
    print(workout) # выводим данные о последних 7 тренировках
    
connection.close() # закрываем соединение с бд
```

#### Примеры использования workout.py (работы с тренировками)
```python
import datetime
from src.workout import StrengthWorkout
strength_workout = StrengthWorkout(
                id=1,
                day=datetime.date(2026, 12, 5),
                workout_type="Силовая",
                weight=80.0,
                repeats=2,
                rest_time=50, 
                score=3,
            ) #  создаём валидную силовую тренировку

next_weight = strength_workout.calculate_next_weight() # вычисляем рекомендуемый вес для следующей тренировки, в нашем случае 77.5

#Пример обработки невалидных данных
try:
    invalid_workout = StrengthWorkout(
        id=5,
        day=datetime.date(2026, 12, 5),
        workout_type="Силовая",
        weight=100000000.0,
        repeats=2,
        rest_time=50,
        score=3,
    )
except ValueError as err:
    print(f'ошибка валидации: {err}') 
```

#### Примеры использования app.py (веб-интерфейса):
```python
from src.app import create_web_interface 
create_web_interface() 
# Для вызова веб интерфейса используйте команду выше из раздела "Запуск веб-приложения"
```

## Глоссарий
- **БД** - база данных

