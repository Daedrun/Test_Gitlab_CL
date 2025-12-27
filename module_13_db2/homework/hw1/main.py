import sqlite3


def has_vaccine_record(
        cursor: sqlite3.Cursor,
        truck_number: str
) -> bool:
    sql = """
    SELECT 1
    FROM table_truck_with_vaccine
    WHERE truck_number = ?
    LIMIT 1
    """
    cursor.execute(sql, (truck_number,))
    return cursor.fetchone() is not None

def check_if_vaccine_has_spoiled(
        cursor: sqlite3.Cursor,
        truck_number: str
) -> bool:
    sql_request = """
        SELECT 1
        FROM table_truck_with_vaccine
        WHERE truck_number = ?
          AND temperature_in_celsius NOT BETWEEN 16 AND 20
        LIMIT 1
        """
    cursor.execute(sql_request, (truck_number,))
    return cursor.fetchone() is not None


if __name__ == '__main__':
    truck_number: str = input('Введите номер грузовика: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        if not has_vaccine_record(cursor, truck_number):
            print("Нет данных по этому грузовику")
        else:
            spoiled = check_if_vaccine_has_spoiled(cursor, truck_number)
            print("Испортилась" if spoiled else "Не испортилась")
        conn.commit()
