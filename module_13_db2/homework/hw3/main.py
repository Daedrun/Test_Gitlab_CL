from datetime import datetime, UTC
import sqlite3

def log_bird(
        cursor: sqlite3.Cursor,
        bird_name: str,
        date_time: str,
) -> None:
    sql_log_bird ="""
    INSERT INTO table_birds
        (date_time,
        bird_name)
    VALUES (?, ?)
    """
    cursor.execute(sql_log_bird, ( date_time, bird_name))


def check_if_such_bird_already_seen(
        cursor: sqlite3.Cursor,
        bird_name: str
) -> bool:
    sql_check = """
        SELECT 1
        FROM table_birds
        WHERE bird_name = ?
        LIMIT 1
        """ #Кстати, да, я не спорю, оператор EXISTS, на который дают ссылку в readme крутой, но зачем он тут?
    cursor.execute(sql_check, (bird_name,))
    return cursor.fetchone() is not None


if __name__ == "__main__":
    print("Программа помощи ЮНатам v0.1")
    name: str = input("Пожалуйста введите имя птицы\n> ")
    count_str: str = input("Сколько птиц вы увидели?\n> ")
    count: int = int(count_str)
    right_now: str = datetime.now(UTC).isoformat() #питону не понравилась оригинальная запись и я её переписал

    with sqlite3.connect("../homework.db") as connection:
        cursor: sqlite3.Cursor = connection.cursor()
        if check_if_such_bird_already_seen(cursor, name): # а ещё тут строки в неправильном порядке были
            print("Такую птицу мы уже наблюдали!")
        log_bird(cursor, name, right_now)

