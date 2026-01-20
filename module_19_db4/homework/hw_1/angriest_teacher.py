import sqlite3

def init_db():
    with sqlite3.connect('../../homework.db') as conn:

        cursor = conn.cursor()

        cursor.execute(
            """
                SELECT
                    t.full_name,
                    AVG(g.grade) AS avg_grade
                FROM assignments_grades g
                JOIN assignments ON g.assisgnment_id = assignments.assisgnment_id
                JOIN teachers t ON assignments.teacher_id = t.teacher_id
                GROUP BY t.teacher_id, t.full_name
                ORDER BY avg_grade ASC
                LIMIT 1;

            """
       )

    row = cursor.fetchone()

    teacher_name, avg_grade = row
    print(f"Преподаватель с наименьшей средней оценкой: {teacher_name}")
    print(f"Средняя оценка по его заданиям: {avg_grade}")

init_db()