import sqlite3

# Появился вопросик, по поводу таких чудищ-юдищ как в 4-м и потенциально в 3-м заданиях.
# Cобственно, я применил 2 разных подхода: человеческий, с питоном и печеньками, и надругательский, но вот вопрос, а какой правильнее?
# С тем, что при взгляде на второй вариант хочется выколоть глаза, всё понятно, но как дела обстоят с быстродействием?
# Например: мне лучше для системы написать ORDER BY или использовать Quik Sort? А с остальной логикой как обстоят дела? Например с математикой AVG или SUM?

salary_poor = """
    SELECT COUNT(salary) 
    FROM salaries	
    WHERE salary < 5000
"""

salary_mid = """
    SELECT ROUND(AVG(salary)) FROM salaries
"""

salary_all ="""
    SELECT * FROM salaries ORDER BY salary
"""
salary_nonbalance = """
    WITH total_count AS (
        SELECT COUNT(*) AS cnt
        FROM salaries
    ),
    top10 AS (
        SELECT salary
        FROM salaries
        ORDER BY salary DESC
        LIMIT (
            SELECT CAST(cnt * 0.1 AS INTEGER)
            FROM total_count
        )
    ),
    sum_top10 AS (
        SELECT SUM(salary) AS x FROM top10
    ),
    sum_total AS (
        SELECT SUM(salary) AS y FROM salaries
    )
    SELECT 100 * ROUND(CAST(x AS REAL) / y, 2) AS percent_top10
    FROM sum_top10, sum_total;
"""

def find_mediane(sorted_list):
    n = len(sorted_list)
    return sorted_list[n // 2]

with sqlite3.connect("hw_4_database.db") as conn:
    cursor = conn.cursor()
    print(cursor.execute(salary_poor).fetchall(), '\n')
    print(cursor.execute(salary_mid).fetchall(), '\n')
    print(find_mediane(cursor.execute(salary_all).fetchall()), '\n')
    print(cursor.execute(salary_nonbalance).fetchall())