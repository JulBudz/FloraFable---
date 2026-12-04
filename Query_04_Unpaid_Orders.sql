USE FloraFable;
GO

-- Запрос 4. Заказы, для которых ещё нет записи об оплате

SELECT
    o.order_id AS Номер_заказа,
    c.full_name AS Клиент,
    o.order_date AS Дата_заказа,
    o.order_status AS Статус_заказа
FROM Orders AS o
INNER JOIN Clients AS c
    ON o.client_id = c.client_id
LEFT JOIN Payments AS p
    ON o.order_id = p.order_id
WHERE p.payment_id IS NULL
ORDER BY o.order_date;
GO