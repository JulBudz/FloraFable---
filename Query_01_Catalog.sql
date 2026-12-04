USE FloraFable;
GO

-- Запрос 1. Каталог товаров с названиями категорий

SELECT
    p.product_id,
    p.product_name AS Товар,
    c.category_name AS Категория,
    p.sale_price AS Цена_продажи,
    p.purchase_price AS Закупочная_цена
FROM Products AS p
INNER JOIN Categories AS c
    ON p.category_id = c.category_id
ORDER BY c.category_name, p.product_name;
GO