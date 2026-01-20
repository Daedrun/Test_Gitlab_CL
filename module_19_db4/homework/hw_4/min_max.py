import sqlite3

def init_db():
    with sqlite3.connect('../../homework.db') as conn:

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT
                (
                    SELECT ROUND(AVG(late_count), 2)
                    FROM (
                        SELECT s.student_id,
                            (
                                SELECT COUNT(*)
                                FROM assignments_grades ag
                                JOIN assignments a ON a.assisgnment_id = ag.assisgnment_id
                                WHERE ag.student_id = s.student_id
                                  AND ag.date > a.due_date
                            ) AS late_count
                        FROM students s
                        WHERE s.group_id = g.group_id
                    ) AS student_late
                ) AS avg_late,
            
                (
                    SELECT MAX(late_count)
                    FROM (
                        SELECT s.student_id,
                            (
                                SELECT COUNT(*)
                                FROM assignments_grades ag
                                JOIN assignments a ON a.assisgnment_id = ag.assisgnment_id
                                WHERE ag.student_id = s.student_id
                                  AND ag.date > a.due_date
                            ) AS late_count
                        FROM students s
                        WHERE s.group_id = g.group_id
                    ) AS student_late
                ) AS max_late,
            
                (
                    SELECT MIN(late_count)
                    FROM (
                        SELECT s.student_id,
                            (
                                SELECT COUNT(*)
                                FROM assignments_grades ag
                                JOIN assignments a ON a.assisgnment_id = ag.assisgnment_id
                                WHERE ag.student_id = s.student_id
                                  AND ag.date > a.due_date
                            ) AS late_count
                        FROM students s
                        WHERE s.group_id = g.group_id
                    ) AS student_late
                ) AS min_late
            
            FROM students_groups g;
            
            """

        )
        rows = cursor.fetchall()

        for avg_late, max_late, min_late in rows:
            print(f" {avg_late:<20} {max_late:<10} {min_late:<10}")

init_db()