USE FloraFable;
GO

-- Запрос 8. Статистика заказов и покупок по каждому клиенту
-- В сумму включаются только выполненные заказы

SELECT
    c.full_name AS Клиент,
    COUNT(DISTINCT o.order_id) AS Количество_заказов,
    COALESCE(
        SUM(
            CASE
                WHEN o.order_status = N'Выполнен'
                    THEN oi.quantity * oi.unit_price
                ELSE 0
            END
        ),
        0
    ) AS Сумма_выполненных_заказов
FROM Clients AS c
LEFT JOIN Orders AS o
    ON c.client_id = o.client_id
LEFT JOIN Order_Items AS oi
    ON o.order_id = oi.order_id
GROUP BY c.client_id, c.full_name
ORDER BY Сумма_выполненных_заказов DESC, c.full_name;
GO