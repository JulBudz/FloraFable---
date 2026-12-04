
USE FloraFable;
GO

CREATE OR ALTER PROCEDURE dbo.usp_CompleteOrder
    @OrderID INT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    BEGIN TRY
        BEGIN TRANSACTION;

        -- 1. Проверяем существование заказа
        IF NOT EXISTS (
            SELECT 1
            FROM Orders
            WHERE order_id = @OrderID
        )
        BEGIN
            THROW 50001, N'Заказ не найден.', 1;
        END;

        -- 2. Проверяем статус заказа
        IF NOT EXISTS (
            SELECT 1
            FROM Orders
            WHERE order_id = @OrderID
              AND order_status = N'В обработке'
        )
        BEGIN
            THROW 50002, N'Заказ должен иметь статус "В обработке".', 1;
        END;

        -- 3. Проверяем наличие позиций в заказе
        IF NOT EXISTS (
            SELECT 1
            FROM Order_Items
            WHERE order_id = @OrderID
        )
        BEGIN
            THROW 50003, N'В заказе нет товаров.', 1;
        END;

        -- 4. Проверяем остатки товаров на складе
        IF EXISTS (
            SELECT 1
            FROM Order_Items AS oi
            OUTER APPLY (
                SELECT
                    SUM(
                        CASE
                            WHEN sm.movement_type = N'Поступление'
                                THEN sm.quantity
                            WHEN sm.movement_type IN (N'Продажа', N'Списание')
                                THEN -sm.quantity
                            ELSE 0
                        END
                    ) AS current_stock
                FROM Stock_Movements AS sm
                WHERE sm.product_id = oi.product_id
            ) AS stock
            WHERE oi.order_id = @OrderID
              AND oi.quantity > COALESCE(stock.current_stock, 0)
        )
        BEGIN
            THROW 50004, N'Недостаточно товаров на складе.', 1;
        END;

        -- 5. Создаём складские операции продажи
        INSERT INTO Stock_Movements (
            product_id,
            supplier_id,
            order_id,
            movement_type,
            quantity,
            reason
        )
        SELECT
            product_id,
            NULL,
            order_id,
            N'Продажа',
            quantity,
            N'Продажа по заказу'
        FROM Order_Items
        WHERE order_id = @OrderID;

        -- 6. Меняем статус заказа
        UPDATE Orders
        SET order_status = N'Выполнен'
        WHERE order_id = @OrderID;

        COMMIT TRANSACTION;

        PRINT N'Заказ успешно завершён. Товары списаны со склада.';

    END TRY
    BEGIN CATCH

        IF XACT_STATE() <> 0
            ROLLBACK TRANSACTION;

        THROW;

    END CATCH;
END;
GO
