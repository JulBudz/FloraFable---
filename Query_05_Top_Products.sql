USE FloraFable;
GO

-- Запрос 5. Пять наиболее продаваемых товаров
-- Учитываются только выполненные заказы

SELECT TOP 5
    p.product_name AS Товар,
    SUM(oi.quantity) AS Продано_единиц
FROM Order_Items AS oi
INNER JOIN Orders AS o
    ON oi.order_id = o.order_id
INNER JOIN Products AS p
    ON oi.product_id = p.product_id
WHERE o.order_status = N'Выполнен'
GROUP BY p.product_id, p.product_name
ORDER BY SUM(oi.quantity) DESC, p.product_name;
GO