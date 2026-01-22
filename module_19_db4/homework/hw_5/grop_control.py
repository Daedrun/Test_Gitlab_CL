import sqlite3

def init_db():
    with sqlite3.connect('../../homework.db') as conn:

        cursor = conn.cursor()

        cursor.execute(
            """
                    SELECT
                        g.group_id,
                    
                        COUNT(DISTINCT s.student_id) AS total_students,
                    
                        ROUND(AVG(ag.grade), 2) AS avg_grade,
                    
                        COUNT(DISTINCT s.student_id)
                            - COUNT(DISTINCT ag.student_id) AS not_submitted_students,
                    
                        COUNT(DISTINCT CASE
                            WHEN ag.date > a.due_date THEN s.student_id
                        END) AS late_students,
                    
                        SUM(
                            CASE
                                WHEN attempts.cnt > 1 THEN attempts.cnt - 1
                                ELSE 0
                            END
                        ) AS retry_count
                    
                    FROM students_groups g
                    JOIN students s
                        ON s.group_id = g.group_id
                    
                    LEFT JOIN assignments_grades ag
                        ON ag.student_id = s.student_id
                    
                    LEFT JOIN assignments a
                        ON a.assisgnment_id = ag.assisgnment_id
                    
                    LEFT JOIN (
                        SELECT
                            student_id,
                            assisgnment_id,
                            COUNT(*) AS cnt
                        FROM assignments_grades
                        GROUP BY student_id, assisgnment_id
                    ) attempts
                        ON attempts.student_id = s.student_id
                    
                    GROUP BY g.group_id
            """
       )
        rows = cursor.fetchall()
        for group_id, total, avg, not_submitted, late, retries in rows:
            print(f"{group_id:<10} {total:<15} {avg:<10} {not_submitted:<12} {late:<15} {retries:<10}")


init_db()