import datetime
from abc import ABC, abstractmethod


class Workout(ABC):
    """Класс-шаблон для тренировок"""

    def __init__(
        self, id: int, day: datetime.date, workout_type: str, rest_time: int, score: int
    ) -> None:
        self.id = id
        self.day = day
        self.workout_type = workout_type
        self.rest_time = rest_time
        self.score = score

    @abstractmethod
    def calculate_next_weight(self) -> float:
        pass


class StrengthWorkout(Workout):
    """Класс для представления силовых тренировок"""

    id: int
    day: datetime.date
    workout_type: str
    weight: float
    repeats: int
    rest_time: int
    score: int

    def validate_data(
        self,
        id: int,
        day: datetime.date,
        workout_type: str,
        weight: float,
        repeats: int,
        rest_time: int,
        score: int,
    ) -> None:

        if id < 1:
            raise ValueError("Номер тренировки является натуральным числом!")

        if day > datetime.date.today():
            raise ValueError("Дата не может быть больше текущей!")

        if not isinstance(workout_type, str):
            raise TypeError("Тренировка это строка!")

        if weight < 0.0:
            raise ValueError("Вес не может быть отрицательным!")

        elif weight > 1000:
            raise ValueError("Человек не может поднять больше 1000 кг!")

        if repeats <= 0:
            raise ValueError("Повторения всегда положительные!")
        if repeats > 1000:
            raise ValueError('Человек не может сделать больше 1000 повторений!')

        if rest_time < 0:
            raise ValueError("Время отдыха не может быть отрицательным!")

        if not 1 <= score <= 10:
            raise ValueError("Оценка тренировки только в диапазоне от 1 до 10!")

    def __init__(
        self,
        id: int,
        day: datetime.date,
        workout_type: str,
        weight: float,
        repeats: int,
        rest_time: int,
        score: int,
    ) -> None:
        self.validate_data(id, day, workout_type, weight, repeats, rest_time, score)
        super().__init__(id, day, workout_type, rest_time, score)
        self.weight = weight
        self.repeats = repeats

    def calculate_next_weight(self) -> float:
        repeats = self.repeats
        score = self.score
        new_weight = self.weight

        if repeats < 5 or score < 4:
            new_weight -= 2.5

        elif repeats >= 10 and score > 6:
            new_weight += 2.5

        if new_weight < 0.0:
            new_weight = 0.0
        return new_weight
