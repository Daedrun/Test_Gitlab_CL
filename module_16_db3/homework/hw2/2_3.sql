SELECT o.order_no, c.full_name, m.full_name
FROM "order" AS o
    INNER JOIN customer AS c
        ON o.customer_id = c.customer_id
    INNER JOIN manager AS m
        ON o.manager_id = m.manager_id
    WHERE c.city <> m.city