USE FloraFable;
GO

-- Запрос 2. Клиенты и оформленные ими заказы

SELECT
    c.full_name AS Клиент,
    c.phone AS Телефон,
    o.order_id AS Номер_заказа,
    o.order_date AS Дата_заказа,
    o.order_status AS Статус
FROM Clients AS c
INNER JOIN Orders AS o
    ON c.client_id = o.client_id
ORDER BY o.order_date DESC;
GO