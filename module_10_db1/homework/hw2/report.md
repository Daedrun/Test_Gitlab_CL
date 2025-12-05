
## Задание 1.  

Ответ:синий, потому что так сказал скрипт, на который я убил чуть больше времени чем это необходимо, вспомнив много вещей, которые я когда-то учил
```
SELECT grp, cnt
FROM (
	SELECT 'DarkBlue' AS grp, COUNT(*) AS cnt 
	FROM table_checkout 
	WHERE phone_id IN (1, 6, 8)
	
	UNION ALL
	
	SELECT 'Gold' AS grp, COUNT(*) AS cnt 
	FROM table_checkout 
	WHERE phone_id = 2
	
	UNION ALL
	
	SELECT 'Red' AS grp, COUNT(*) AS cnt 
	FROM table_checkout 
	WHERE phone_id IN (3, 7, 9)
	
	UNION ALL
	
	SELECT 'LiteBlue' AS grp, COUNT(*) AS cnt
	FROM table_checkout  
	WHERE phone_id IN (4, 5)
) t
ORDER BY cnt DESC
LIMIT 4;
```
## Задание 2  
Ответ: так же синие. Скрипт всё показал

## Задание 3  
Ответ: золотые

***

Просто хочу сказать, это задание очень смешное, потому что хорошо отражает положение вещей. Довелось мне поработать в одной торговой сети и это так похоже на наше руководство.
Они будут искать причину плохих продаж в чём угодно: в цвете товара, плохих покупателях, в том что менеджер забыл взять планшет на планёрку,
но не в том, что ваш товар это колхозный фэшн, за 123к, для бабулек с зубами цвета этого телефона :)