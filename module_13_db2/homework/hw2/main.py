import sqlite3
import csv

def delete_wrong_fees(
        cursor: sqlite3.Cursor,
        wrong_fees_file: str
) -> None:
    sql_new_table =  """
        CREATE TEMP TABLE wrong_fees (
            car_number TEXT,
            "timestamp" TEXT
        )
    """
    delete_sql_fees = """
        DELETE FROM table_fees AS tf
            WHERE EXISTS(
                SELECT 1
                FROM wrong_fees wf
                WHERE wf.car_number = tf.truck_number
                  AND wf."timestamp" = tf."timestamp"
            )
    """


    cursor.execute(sql_new_table)

    with open(wrong_fees_file, newline="", encoding="utf-8")as f:
        reader = csv.DictReader(f)
        rows = [
            (row["car_number"], row ["timestamp"])
            for row in reader
        ]
        cursor.executemany(
            "INSERT INTO wrong_fees (car_number, timestamp) VALUES (?, ?)",
            rows
        )

    cursor.execute(delete_sql_fees)

    # Это задание вогнало меня в небольшую фрустрацию
    # Мне не нравится это решение, но нейронка сказала, что оно более правильное чем то что я сделал изначально. Оно кажется костыльным,
    # с созданием новой бд, записью туда csv файла и такая пляска с бубном, похожа на цирк. Изначально я шёл в сторону записи этого файла в список
    # с последующим поиском в sql файле совпадающих элементов. Это действительно стандарт sql? То есть в реальной разработке применяют его?
    # Создать лишнюю бд в памяти для системы легче чем пройтись по списку?


if __name__ == "__main__":
    with sqlite3.connect("../homework.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        delete_wrong_fees(cursor, "../wrong_fees.csv")
        conn.commit()
