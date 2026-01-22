import sqlite3

def init_db():
    with sqlite3.connect('../../homework.db') as conn:

        cursor = conn.cursor()

        cursor.execute( # как же вложенными запросами проще работать
            """
                SELECT
                
                    ROUND(
                        AVG(
                            grade
                        ), 2
                    )
                
                FROM assignments_grades
                WHERE assisgnment_id IN
                        (
                            SELECT
                                assisgnment_id
                            FROM assignments a
                            WHERE assignment_text LIKE '%прочитать%'
                           OR assignment_text LIKE '%выучить%'
                                    
                        )
            """
       )
        row = cursor.fetchone()
        print(f"Средняя оценка по выбранным заданиям: {row[0]}")


init_db()