import pytest

from src.workout import StrengthWorkout


def test_workout_calculate_next_weight_success(workouts) -> None:
    cur_workouts = workouts
    workout_1 = StrengthWorkout(**cur_workouts[0])
    assert workout_1.calculate_next_weight() == 77.5

    workout_2 = StrengthWorkout(**cur_workouts[1])
    assert workout_2.calculate_next_weight() == 75.5


def test_workout_calculate_negative_weight_returns_zero(workouts) -> None:
    workout_negative = StrengthWorkout(**workouts[-1])

    assert workout_negative.calculate_next_weight() == 0.0



# workout_2 = Workout(**workouts[1])
#
#
# # if repeats >= 10 and score >= 7:
# #     + 2.5 кг
# #
# # elif 5 <= repeats < 10 and 4 <= score < 7:
# #     оставить вес
# #
# # elif repeats <= 4 and score < 4:
# #     - вес
# #
# # else:
# #     оставить вес
# #
# # Для mvp либо надо либо округлять (пока сделаем так, а потом перепишем бд)
