import datetime
from typing import Any

import pytest

from src.workout import StrengthWorkout


def test_strength_workout_calculate_next_weight_success(workouts) -> None:
    cur_workouts = workouts
    workout_1 = StrengthWorkout(**cur_workouts[0])
    assert workout_1.calculate_next_weight() == 77.5

    workout_2 = StrengthWorkout(**cur_workouts[1])
    assert workout_2.calculate_next_weight() == 75.5

    workout_3 = StrengthWorkout(**cur_workouts[2])
    assert workout_3.calculate_next_weight() == 75


def test_strength_workout_calculate_negative_weight_returns_zero(workouts) -> None:
    workout_negative = StrengthWorkout(**workouts[-1])

    assert workout_negative.calculate_next_weight() == 0.0


@pytest.mark.parametrize(
    "bad_data",
    [
        {
            "id": 0,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 0.0,
            "repeats": 1,
            "rest_time": 1,
            "score": 1,
        },
        {
            "id": 1,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 0.0,
            "repeats": 10000000,
            "rest_time": 1,
            "score": 1,
        },
        {
            "id": 1,
            "day": datetime.date(4000, 12, 5),
            "workout_type": "Силовая",
            "weight": 0.0,
            "repeats": 1,
            "rest_time": 1,
            "score": 1,
        },
        {
            "id": 5,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": -15.0,
            "repeats": 2,
            "rest_time": 50,
            "score": 3,
        },
        {
            "id": 5,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 100000000,
            "repeats": 2,
            "rest_time": 50,
            "score": 3,
        },
        {
            "id": 5,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 0.0,
            "repeats": -1,
            "rest_time": 50,
            "score": 3,
        },
        {
            "id": 5,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 0.0,
            "repeats": 1,
            "rest_time": -200,
            "score": 3,
        },
        {
            "id": 5,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 0.0,
            "repeats": 1,
            "rest_time": 1,
            "score": -10,
        },
    ],
)
def test_strength_workout_bad_data_raises_value_error(bad_data: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        _ = StrengthWorkout(**bad_data)


def test_strength_workout_bad_workout_type_raises_value_error() -> None:
    bad_data: dict[str, Any] = {
        "id": 5,
        "day": datetime.date(2026, 12, 5),
        "workout_type": 1,
        "weight": 0.0,
        "repeats": 1,
        "rest_time": 1,
        "score": 1,
    }
    with pytest.raises(TypeError):
        _ = StrengthWorkout(**bad_data)
