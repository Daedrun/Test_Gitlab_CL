import sqlite3
import random

def generate_test_data(
        cursor: sqlite3.Cursor,
        number_of_groups: int
) -> None:
    if not 4 <= number_of_groups <= 16:
        raise ValueError('Количество групп должно быть от 4 до 16')

    #мне надоело делать это вручную при тестах
    cursor.execute("DELETE FROM uefa_draw")
    cursor.execute("DELETE FROM uefa_commands")

    teams = []

    levels = (
            ['strong'] * number_of_groups +
            ['medium'] * (number_of_groups * 2) +
            ['weak'] * number_of_groups
    )

    random.shuffle(levels)


    team_id = 1
    for level in levels:
        teams.append((
            team_id,
            f'Team_{team_id}',
            f'Country_{team_id}',
            level
        ))
        team_id += 1

    cursor.executemany(
        """
        INSERT INTO uefa_commands (command_number,command_name,command_country,command_level)
        VALUES (?, ?, ?, ?)
        """,
        teams
    )


    random.shuffle(teams)

    draw = []

    for group_id in range(1, number_of_groups + 1):
        for level in ['strong', 'medium', 'medium', 'weak']:
            for i, team in enumerate(teams):
                if team[3] == level:
                    draw.append((team[0], group_id))
                    teams.pop(i)
                    break

    cursor.executemany(
        """
        INSERT INTO uefa_draw (command_number,group_number)
        VALUES (?, ?)
        """,
        draw
    )


if __name__ == '__main__':
    number_of_groups: int = int(input('Введите количество групп (от 4 до 16): '))
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        generate_test_data(cursor, number_of_groups)
        conn.commit()
