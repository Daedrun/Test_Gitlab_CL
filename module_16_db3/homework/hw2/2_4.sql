SELECT  o.order_no, c.full_name
FROM "order" AS o
    INNER JOIN customer AS c
        ON o.customer_id = c.customer_id
    WHERE o.manager_id IS NULL;