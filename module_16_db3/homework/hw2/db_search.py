import sqlite3

def get_connection():
    return sqlite3.connect('database.db')


def first_ex():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
                SELECT  o.date, o.purchase_amount, 
                        c.full_name, m.full_name
                FROM "order" AS o
                    INNER JOIN customer AS c
                        ON o.customer_id = c.customer_id
                    INNER JOIN manager AS m
                        ON o.manager_id = m.manager_id
                """)

def second_ex():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
                SELECT c.full_name
                FROM customer AS c
                    LEFT OUTER JOIN "order" AS o
                        ON o.customer_id = c.customer_id
                WHERE o.customer_id IS NULL;
                """)

def third_ex():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
                SELECT o.order_no, c.full_name, m.full_name
                FROM "order" AS o
                    INNER JOIN customer AS c
                        ON o.customer_id = c.customer_id
                    INNER JOIN manager AS m
                        ON o.manager_id = m.manager_id
                WHERE c.city <> m.city
                """)

def fourth_ex():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
                SELECT  o.order_no, c.full_name
                FROM "order" AS o
                    INNER JOIN customer AS c
                        ON o.customer_id = c.customer_id
                    WHERE o.manager_id IS NULL;
                """)