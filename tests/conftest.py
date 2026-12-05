import datetime
from typing import Any

import pytest


@pytest.fixture
def workouts() -> list[dict[str, Any]]:
    return [
        {
            "id": 5,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 80.0,
            "repeats": 2,
            "rest_time": 50,
            "score": 3,
        },
        {
            "id": 4,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 75.5,
            "repeats": 9,
            "rest_time": 200,
            "score": 8,
        },
        {
            "id": 3,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 72.5,
            "repeats": 11,
            "rest_time": 90,
            "score": 8,
        },
        {
            "id": 2,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 77.5,
            "repeats": 5,
            "rest_time": 120,
            "score": 5,
        },
        {
            "id": 1,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 75.0,
            "repeats": 1,
            "rest_time": 0,
            "score": 1,
        },
        {
            "id": 5,
            "day": datetime.date(2026, 12, 5),
            "workout_type": "Силовая",
            "weight": 0.0,
            "repeats": 2,
            "rest_time": 50,
            "score": 3,
        },
    ]
