import sqlite3
from collections import deque
from datetime import datetime, timedelta

SPORT_TO_WEEKDAY = {
    'футбол': 0,
    'хоккей': 1,
    'шахматы': 2,
    'SUP сёрфинг': 3,
    'бокс': 4,
    'Dota2': 5,
    'шах-бокс': 6,
}


SHIFT_SIZE = 10
TOTAL_DAYS = 366



def update_work_schedule(cursor: sqlite3.Cursor) -> None:
    cursor.execute("DELETE FROM table_friendship_schedule")
    current_date = datetime.today().date()


    cursor.execute(
        "SELECT id, preferable_sport FROM table_friendship_employees"
    )
    workers = cursor.fetchall()

    if len(workers) < SHIFT_SIZE:
        raise ValueError("Недостаточно сотрудников для формирования смен")

    forbidden = {day: set() for day in SPORT_TO_WEEKDAY}
    for id, preferable_sport in workers:
        forbidden[preferable_sport].add(id)

    queue = deque(id for id, _ in workers)

    worker_sport = {id: sport for id, sport in workers}

    for day_number in range(TOTAL_DAYS):
        day_date = current_date + timedelta(days=day_number)
        hobbytoday = day_date.weekday()

        shift = []
        checked = 0

        while len(shift) < SHIFT_SIZE and checked < len(queue):
            worker = queue.popleft()
            checked += 1

            if SPORT_TO_WEEKDAY[worker_sport[worker]] != hobbytoday:
                shift.append(worker)

            queue.append(worker)

        if len(shift) < SHIFT_SIZE:
            hobbies = [
                'футболистов',
                'хоккеистов',
                'шахматистов',
                'сёрферов',
                'боксёров',
                'психопатов',
                'шахбок... Что, простите?',
            ]
            raise ValueError(
                f"Поздравляем! У вас предприятие полное {hobbies[day_number]}!"
            )

        cursor.executemany(
            """
            INSERT INTO table_friendship_schedule (date, employee_id)
            VALUES (?, ?)
            """,
            [(day_date.strftime("%Y-%m-%d"), w) for w in shift]
        )


if __name__ == '__main__':
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        update_work_schedule(cursor)
        conn.commit()
