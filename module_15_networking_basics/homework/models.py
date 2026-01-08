import sqlite3

def get_connection():
    return sqlite3.connect('hotel.db')

def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS rooms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            floor INTEGER,
            beds INTEGER,
            guest_num INTEGER,
            price INTEGER
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_id INTEGER,
            check_in INTEGER,
            check_out INTEGER
        )
        """)


def add_room(floor, beds, guest_num, price):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO rooms (floor, beds, guest_num, price)
            VALUES (?, ?, ?, ?)
            """,
            (floor, beds, guest_num, price)
        )
        conn.commit()


def get_all_rooms():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM rooms")
        return cursor.fetchall()


def get_booked_room_ids():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT room_id FROM bookings")
        return {row[0] for row in cursor.fetchall()}


def add_booking(room_id, check_in, check_out):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO bookings (room_id, check_in, check_out)
            VALUES (?, ?, ?)
            """,
            (room_id, check_in, check_out)
        )
        conn.commit()
