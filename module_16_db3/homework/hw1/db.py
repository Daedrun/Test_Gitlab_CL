import sqlite3

def get_connection():
    return sqlite3.connect('database.db')

def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS director (
            dir_id INTEGER PRIMARY KEY AUTOINCREMENT,
            dir_first_name VARCHAR(50) NOT NULL,
            dir_last_name VARCHAR(50) NOT NULL
        )
        """)


        cursor.execute("""
        CREATE TABLE IF NOT EXISTS movie (
            mov_id INTEGER PRIMARY KEY AUTOINCREMENT,
            mov_title VARCHAR(50) NOT NULL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS actor (
            act_id INTEGER PRIMARY KEY AUTOINCREMENT,
            act_first_name VARCHAR(50) NOT NULL,
            act_last_name VARCHAR(50) NOT NULL,
            act_gender VARCHAR(1) NOT NULL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS movie_direction (
            dir_id INTEGER NOT NULL,
            mov_id INTEGER NOT NULL,
            PRIMARY KEY (dir_id, mov_id),
            FOREIGN KEY (dir_id) REFERENCES director (dir_id),
            FOREIGN KEY (mov_id) REFERENCES movie (mov_id) ON DELETE CASCADE
            
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS oscar_awarded (
            award_id INTEGER PRIMARY KEY AUTOINCREMENT,
            mov_id INTEGER NOT NULL,
            FOREIGN KEY (mov_id) REFERENCES movie (mov_id) ON DELETE CASCADE

        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS movie_cast (
            act_id INTEGER NOT NULL,
            mov_id INTEGER NOT NULL,
            role VARCHAR(50) NOT NULL,
            PRIMARY KEY (act_id, mov_id),
            FOREIGN KEY (act_id) REFERENCES actor (act_id) ON DELETE CASCADE,
            FOREIGN KEY (mov_id) REFERENCES movie (mov_id) ON DELETE CASCADE
            
        )
        """)


init_db()