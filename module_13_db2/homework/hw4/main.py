import sqlite3

GOLD_STANDART = 100_000

def get_ivan_salary(cursor: sqlite3.Cursor):
    return  cursor.execute("SELECT salary FROM table_effective_manager WHERE name = ?",('Иван Совин',)).fetchone()[0]


def ivan_sovin_the_most_effective(
        cursor: sqlite3.Cursor,
        name: str,
) -> None:
    if name == 'Иван Совин':
        return
    cursor.execute(
        """
        SELECT salary
        FROM table_effective_manager
        WHERE name = ?
        """,
        (name,)
    )
    row = cursor.fetchone()
    if row is None:
        print("Такого сотрудника не существует")
        return

    current_salary = row[0]
    new_salary = current_salary * 1.1


    if new_salary > GOLD_STANDART:
        print(f"{name}Уволен :<")
        cursor.execute(
            """
            DELETE FROM table_effective_manager
            WHERE name = ?
            """,
            (name,)
        )
    else:
        print("Повышаем зарплату")
        cursor.execute(
            """
            UPDATE table_effective_manager
            SET salary = ?
            WHERE name = ?
            """,
            (new_salary, name)
        )


if __name__ == '__main__':
    name: str = input('Введите имя сотрудника: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        ivan_sovin_the_most_effective(cursor, name)
        conn.commit()
