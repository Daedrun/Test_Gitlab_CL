import sqlite3

def init_db():
    with sqlite3.connect('../../homework.db') as conn:

        cursor = conn.cursor()

        cursor.execute(
            """
                SELECT s.full_name
                FROM students s
                WHERE s.group_id IN (
                    SELECT DISTINCT s.group_id
                    FROM assignments a
                    WHERE a.teacher_id = (
                        SELECT t.teacher_id
                        FROM teachers t
                        WHERE t.teacher_id = (
                            SELECT teacher_id
                            FROM assignments a2
                            JOIN assignments_grades g ON a2.assisgnment_id = g.assisgnment_id
                            GROUP BY a2.teacher_id
                            ORDER BY AVG(g.grade) DESC
                            LIMIT 1
        )
    )
);


            """
       )
        rows = cursor.fetchall()

        for i, (full_name,) in enumerate(rows, start=1):
            print(f"{i}. {full_name}")


init_db()