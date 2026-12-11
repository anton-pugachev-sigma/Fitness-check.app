import pymysql.cursors
import streamlit as st

from src.database import (
    create_connection_fitness_db,
    insert_workout,
    select_last_seven_workout,
)
from src.workout import StrengthWorkout


def create_web_interface() -> None:
    st.set_page_config(page_title="Fitness app", page_icon="🏋️")
    st.markdown("# Fitness app", unsafe_allow_html=True)
    connection = create_connection_fitness_db()

    if connection is None:
        st.error("Ошибка БД")
        st.stop()

    with st.form("workout_form"):
        day = st.date_input("Дата тренировки")
        workout_type = st.selectbox("Тип", ["Силовая", "Кардио"])
        weight = st.number_input("Вес", min_value=0.0)
        repeats = st.number_input("Количество повторений", min_value=1)
        rest_time = st.number_input("Время отдыха", min_value=0)
        score = st.slider("Оценка тренировки", 1, 10)
        submitted = st.form_submit_button("Сохранить данные")

    if submitted:
        try:
            StrengthWorkout(
                id=1,
                day=day,
                workout_type=workout_type,
                weight=weight,
                repeats=repeats,
                rest_time=rest_time,
                score=score,
            )
            insert_success_flag = insert_workout(
                connection, day, workout_type, weight, repeats, rest_time, score
            )
            if insert_success_flag:
                st.toast("Ваша тренировка записана! 💪", icon="✅")
            else:
                st.error("Ошибка БД")
        except (ValueError, TypeError) as err:
            st.error(str(err))

    try:
        rows = select_last_seven_workout(connection)[0]
    except pymysql.MySQLError:
        st.error("Произошла ошибка при работе с Базой данных")
        rows = None

    if rows:
        workout = StrengthWorkout(**rows[0])
        next_weight = workout.calculate_next_weight()
        st.info(f"Рекомендуемый вес для следующей тренировки: {next_weight}")
    else:
        st.info("Добавьте первую тренировку для расчёта рекомендаций")

    metrics_map = {
        "Вес (кг)": "weight",
        "Повторения": "repeats",
        "Отдых (сек)": "rest_time",
    }
    metric = st.selectbox("Что показать на графике?", metrics_map.values())

    with st.expander("📋 График прогресса (последние 7 тренировок)"):

        if rows:
            st.bar_chart(rows, x="id", y=metric)

    connection.close()


if __name__ == "__main__":
    create_web_interface()
