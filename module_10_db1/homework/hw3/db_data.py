import sqlite3
sql_take_counts = """
SELECT COUNT(*) FROM `table_1`
UNION ALL
SELECT COUNT(*) FROM `table_2`
UNION ALL
SELECT COUNT(*) FROM `table_3`
"""

sql_take_distinct = """
SELECT COUNT(DISTINCT value) FROM table_1
"""

sql_distinct_tables = """
SELECT COUNT(*) FROM (
    SELECT value FROM table_1
    INTERSECT 
    SELECT value FROM table_2
)
"""

sql_distinct_alltables = """
SELECT COUNT(*) FROM (
    SELECT value FROM table_1
    INTERSECT 
    SELECT value FROM table_2
    INTERSECT 
    SELECT value FROM table_3
)
"""
with sqlite3.connect("hw_3_database.db") as conn:
    cursor = conn.cursor()
    print(cursor.execute(sql_take_counts).fetchall(), '\n')
    print(cursor.execute(sql_take_distinct).fetchall(), '\n')
    print(cursor.execute(sql_distinct_tables).fetchall(), '\n')
    print(cursor.execute(sql_distinct_alltables).fetchall(), '\n')