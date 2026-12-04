
USE FloraFable;
GO

-- 1. Представление: остатки товаров на складе
CREATE OR ALTER VIEW vw_Stock_Balance
AS
SELECT
    p.product_id,
    p.product_name AS Товар,
    c.category_name AS Категория,
    COALESCE(
        SUM(
            CASE
                WHEN sm.movement_type = N'Поступление'
                    THEN sm.quantity
                WHEN sm.movement_type IN (N'Продажа', N'Списание')
                    THEN -sm.quantity
                ELSE 0
            END
        ), 0
    ) AS Остаток
FROM Products AS p
INNER JOIN Categories AS c
    ON p.category_id = c.category_id
LEFT JOIN Stock_Movements AS sm
    ON p.product_id = sm.product_id
GROUP BY
    p.product_id,
    p.product_name,
    c.category_name;
GO

-- 2. Представление: выполненные продажи
CREATE OR ALTER VIEW vw_Completed_Sales
AS
SELECT
    o.order_id AS Номер_заказа,
    o.order_date AS Дата_заказа,
    cl.full_name AS Клиент,
    p.product_name AS Товар,
    c.category_name AS Категория,
    oi.quantity AS Количество,
    oi.unit_price AS Цена_за_единицу,
    oi.quantity * oi.unit_price AS Стоимость_позиции
FROM Orders AS o
INNER JOIN Clients AS cl
    ON o.client_id = cl.client_id
INNER JOIN Order_Items AS oi
    ON o.order_id = oi.order_id
INNER JOIN Products AS p
    ON oi.product_id = p.product_id
INNER JOIN Categories AS c
    ON p.category_id = c.category_id
WHERE o.order_status = N'Выполнен';
GO

PRINT N'Представления FloraFable успешно созданы!';
GO
