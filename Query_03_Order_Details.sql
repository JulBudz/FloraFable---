USE FloraFable;
GO

-- Запрос 3. Подробный состав заказов

SELECT
    o.order_id AS Номер_заказа,
    c.full_name AS Клиент,
    p.product_name AS Товар,
    oi.quantity AS Количество,
    oi.unit_price AS Цена_за_единицу,
    oi.quantity * oi.unit_price AS Стоимость_позиции
FROM Orders AS o
INNER JOIN Clients AS c
    ON o.client_id = c.client_id
INNER JOIN Order_Items AS oi
    ON o.order_id = oi.order_id
INNER JOIN Products AS p
    ON oi.product_id = p.product_id
ORDER BY o.order_id, p.product_name;
GO