import sqlite3

def init_db():
    with sqlite3.connect('../../homework.db') as conn:

        cursor = conn.cursor()

        cursor.execute( #Мне нравится это задание ибо тут в топах выдаёт людей с одной оценкой. Хорошо иметь средний балл 10, когда это твоя единственная оценка :)
            """
                    SELECT
                        s.full_name,
                        AVG(g.grade) AS avg_grade
                    FROM students s
                    JOIN assignments_grades g ON g.student_id = s.student_id
                    GROUP BY s.student_id, s.full_name
                    ORDER BY avg_grade DESC
                    LIMIT 10;

            """
       )
        rows = cursor.fetchall()

        for i, (full_name, avg_grade) in enumerate(rows, start=1):
            print(f"{i:<3} {full_name:<25} {avg_grade:>15}")


init_db()