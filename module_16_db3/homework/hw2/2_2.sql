SELECT c.full_name
    FROM customer AS c
        LEFT OUTER JOIN "order" AS o
            ON o.customer_id = c.customer_id
    WHERE o.customer_id IS NULL;