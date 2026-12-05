import datetime
from abc import ABC, abstractmethod


class Workout(ABC):
    """Класс-шаблон для тренировок"""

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

    def __init__(
        self,
        id: int,
        day: datetime.date,
        workout_type: str,
        weight: float,
        repeats: int,
        rest_time: int,
        score: int,
    ):
        self.id = id
        self.day = day
        self.workout_type = workout_type
        self.weight = weight
        self.repeats = repeats
        self.rest_time = rest_time
        self.score = score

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
