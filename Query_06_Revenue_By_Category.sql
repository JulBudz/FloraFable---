USE FloraFable;
GO

-- Запрос 6. Выручка по категориям
-- Учитываются только выполненные заказы

SELECT
    c.category_name AS Категория,
    SUM(oi.quantity * oi.unit_price) AS Выручка
FROM Order_Items AS oi
INNER JOIN Orders AS o
    ON oi.order_id = o.order_id
INNER JOIN Products AS p
    ON oi.product_id = p.product_id
INNER JOIN Categories AS c
    ON p.category_id = c.category_id
WHERE o.order_status = N'Выполнен'
GROUP BY c.category_id, c.category_name
HAVING SUM(oi.quantity * oi.unit_price) > 1000
ORDER BY SUM(oi.quantity * oi.unit_price) DESC;
GO