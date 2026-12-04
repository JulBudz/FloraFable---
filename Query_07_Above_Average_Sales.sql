USE FloraFable;
GO

-- Запрос 7. Товары, количество продаж которых выше среднего
-- Среднее рассчитывается по суммарному количеству
-- проданных единиц каждого товара

SELECT
    p.product_name AS Товар,
    SUM(oi.quantity) AS Продано_единиц
FROM Products AS p
INNER JOIN Order_Items AS oi
    ON p.product_id = oi.product_id
INNER JOIN Orders AS o
    ON oi.order_id = o.order_id
WHERE o.order_status = N'Выполнен'
GROUP BY p.product_id, p.product_name
HAVING SUM(oi.quantity) >
(
    SELECT AVG(
        CAST(sales_by_product.TotalQuantity AS DECIMAL(18, 2))
    )
    FROM
    (
        SELECT
            oi2.product_id,
            SUM(oi2.quantity) AS TotalQuantity
        FROM Order_Items AS oi2
        INNER JOIN Orders AS o2
            ON oi2.order_id = o2.order_id
        WHERE o2.order_status = N'Выполнен'
        GROUP BY oi2.product_id
    ) AS sales_by_product
)
ORDER BY SUM(oi.quantity) DESC;
GO