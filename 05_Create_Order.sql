
USE FloraFable;
GO

-- 1. Создаём табличный тип для передачи товаров в заказ
IF TYPE_ID(N'dbo.OrderItemType') IS NULL
BEGIN
    EXEC(N'
        CREATE TYPE dbo.OrderItemType AS TABLE
        (
            product_id INT NOT NULL PRIMARY KEY,
            quantity INT NOT NULL
        );
    ');
END;
GO

-- 2. Создаём процедуру оформления заказа
CREATE OR ALTER PROCEDURE dbo.usp_CreateOrder
    @ClientID INT,
    @Items dbo.OrderItemType READONLY
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    BEGIN TRY
        BEGIN TRANSACTION;

        -- Проверяем наличие клиента
        IF NOT EXISTS (
            SELECT 1
            FROM Clients
            WHERE client_id = @ClientID
        )
        BEGIN
            THROW 50011, N'Клиент не найден.', 1;
        END;

        -- Проверяем, что заказ содержит товары
        IF NOT EXISTS (SELECT 1 FROM @Items)
        BEGIN
            THROW 50012, N'Необходимо добавить хотя бы один товар.', 1;
        END;

        -- Проверяем количество товаров
        IF EXISTS (
            SELECT 1
            FROM @Items
            WHERE quantity <= 0
        )
        BEGIN
            THROW 50013, N'Количество товара должно быть больше нуля.', 1;
        END;

        -- Проверяем существование товаров
        IF EXISTS (
            SELECT 1
            FROM @Items AS i
            LEFT JOIN Products AS p
                ON i.product_id = p.product_id
            WHERE p.product_id IS NULL
        )
        BEGIN
            THROW 50014, N'Один или несколько товаров не найдены.', 1;
        END;

        -- Создаём заказ
        DECLARE @CreatedOrders TABLE
        (
            order_id INT
        );

        INSERT INTO Orders (
            client_id,
            order_status
        )
        OUTPUT INSERTED.order_id
            INTO @CreatedOrders(order_id)
        VALUES (
            @ClientID,
            N'Новый'
        );

        DECLARE @NewOrderID INT;

        SELECT @NewOrderID = order_id
        FROM @CreatedOrders;

        -- Добавляем товары и фиксируем цены на момент заказа
        INSERT INTO Order_Items (
            order_id,
            product_id,
            quantity,
            unit_price,
            unit_cost
        )
        SELECT
            @NewOrderID,
            p.product_id,
            i.quantity,
            p.sale_price,
            p.purchase_price
        FROM @Items AS i
        INNER JOIN Products AS p
            ON i.product_id = p.product_id;

        COMMIT TRANSACTION;

        -- Возвращаем информацию о созданном заказе
        SELECT
            o.order_id AS Номер_заказа,
            o.order_status AS Статус,
            cl.full_name AS Клиент,
            SUM(oi.quantity * oi.unit_price) AS Сумма_заказа
        FROM Orders AS o
        INNER JOIN Clients AS cl
            ON o.client_id = cl.client_id
        INNER JOIN Order_Items AS oi
            ON o.order_id = oi.order_id
        WHERE o.order_id = @NewOrderID
        GROUP BY
            o.order_id,
            o.order_status,
            cl.full_name;

    END TRY
    BEGIN CATCH

        IF XACT_STATE() <> 0
            ROLLBACK TRANSACTION;

        THROW;

    END CATCH;
END;
GO

PRINT N'Процедура оформления заказа успешно создана!';
GO
