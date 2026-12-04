USE FloraFable;
GO

SET XACT_ABORT ON;

BEGIN TRY
    BEGIN TRANSACTION;

    -- Защита от повторного заполнения
    IF EXISTS (SELECT 1 FROM Categories)
       OR EXISTS (SELECT 1 FROM Products)
       OR EXISTS (SELECT 1 FROM Clients)
       OR EXISTS (SELECT 1 FROM Suppliers)
       OR EXISTS (SELECT 1 FROM Orders)
       OR EXISTS (SELECT 1 FROM Order_Items)
       OR EXISTS (SELECT 1 FROM Stock_Movements)
       OR EXISTS (SELECT 1 FROM Payments)
    BEGIN
        THROW 50001, N'База уже содержит данные. Повторное заполнение отменено.', 1;
    END;

    -- 1. Категории
    INSERT INTO Categories (category_name, description)
    VALUES
    (N'Срезанные цветы', N'Отдельные цветы для продажи'),
    (N'Букеты', N'Готовые цветочные композиции'),
    (N'Комнатные растения', N'Растения в горшках'),
    (N'Упаковка', N'Материалы для оформления'),
    (N'Подарки', N'Дополнительные товары');

    -- 2. Поставщики
    INSERT INTO Suppliers
        (supplier_name, phone, email, address)
    VALUES
    (N'Оптовый поставщик цветов', N'+7-900-100-0001',
     N'flowers@example.com', N'Цветочная улица, 1'),
    (N'Розовый сад', N'+7-900-100-0002',
     N'roses@example.com', N'Садовая улица, 2'),
    (N'Зелёный мир', N'+7-900-100-0003',
     N'plants@example.com', N'Парковая улица, 3'),
    (N'Упаковка-Профи', N'+7-900-100-0004',
     N'pack@example.com', N'Промышленная улица, 4'),
    (N'Подарочный мир', N'+7-900-100-0005',
     N'gifts@example.com', N'Центральная улица, 5');

    -- 3. Товары
    INSERT INTO Products
        (category_id, product_name, sale_price, purchase_price)
    SELECT
        c.category_id,
        v.product_name,
        v.sale_price,
        v.purchase_price
    FROM (VALUES
        (N'Срезанные цветы', N'Роза красная', 250.00, 120.00),
        (N'Срезанные цветы', N'Роза белая', 260.00, 125.00),
        (N'Срезанные цветы', N'Тюльпан микс', 150.00, 70.00),

        (N'Букеты', N'Букет Нежность', 3500.00, 2100.00),
        (N'Букеты', N'Букет Весенний', 4200.00, 2600.00),
        (N'Букеты', N'Букет Комплимент', 2800.00, 1600.00),

        (N'Комнатные растения', N'Орхидея фаленопсис', 2200.00, 1300.00),
        (N'Комнатные растения', N'Спатифиллум', 1400.00, 800.00),
        (N'Комнатные растения', N'Фикус', 1800.00, 1000.00),

        (N'Упаковка', N'Бумага крафт', 150.00, 50.00),
        (N'Упаковка', N'Лента атласная', 100.00, 30.00),
        (N'Упаковка', N'Коробка подарочная', 450.00, 200.00),

        (N'Подарки', N'Открытка', 100.00, 25.00),
        (N'Подарки', N'Ваза стеклянная', 900.00, 500.00),
        (N'Подарки', N'Мягкая игрушка', 1200.00, 650.00)
    ) AS v(category_name, product_name, sale_price, purchase_price)
    JOIN Categories c
        ON c.category_name = v.category_name;

    -- 4. Клиенты
    INSERT INTO Clients (full_name, phone, email, address)
    VALUES
    (N'Анна Иванова', N'+7-901-111-0001', N'anna@example.com', N'Улица 1'),
    (N'Мария Петрова', N'+7-901-111-0002', N'maria@example.com', N'Улица 2'),
    (N'Алексей Смирнов', N'+7-901-111-0003', N'alex@example.com', N'Улица 3'),
    (N'Елена Соколова', N'+7-901-111-0004', N'elena@example.com', N'Улица 4'),
    (N'Дмитрий Волков', N'+7-901-111-0005', N'dmitry@example.com', N'Улица 5'),
    (N'Ольга Морозова', N'+7-901-111-0006', N'olga@example.com', N'Улица 6'),
    (N'Ирина Кузнецова', N'+7-901-111-0007', N'irina@example.com', N'Улица 7'),
    (N'Максим Орлов', N'+7-901-111-0008', N'maxim@example.com', N'Улица 8'),
    (N'София Фёдорова', N'+7-901-111-0009', N'sofia@example.com', N'Улица 9'),
    (N'Никита Павлов', N'+7-901-111-0010', N'nikita@example.com', N'Улица 10');

    -- 5. Заказы
    DECLARE @OrderMap TABLE
    (
        client_id INT PRIMARY KEY,
        order_id INT NOT NULL
    );

    INSERT INTO Orders (client_id, order_date, order_status)
    OUTPUT inserted.client_id, inserted.order_id
        INTO @OrderMap (client_id, order_id)
    SELECT
        c.client_id,
        v.order_date,
        v.order_status
    FROM (VALUES
        (N'Анна Иванова', CAST('2026-11-01T10:00:00' AS datetime2), N'Выполнен'),
        (N'Мария Петрова', CAST('2026-11-02T11:30:00' AS datetime2), N'Выполнен'),
        (N'Алексей Смирнов', CAST('2026-11-03T12:00:00' AS datetime2), N'Выполнен'),
        (N'Елена Соколова', CAST('2026-11-04T13:15:00' AS datetime2), N'Выполнен'),
        (N'Дмитрий Волков', CAST('2026-11-05T14:00:00' AS datetime2), N'Выполнен'),
        (N'Ольга Морозова', CAST('2026-11-06T15:30:00' AS datetime2), N'Выполнен'),
        (N'Ирина Кузнецова', CAST('2026-11-07T10:45:00' AS datetime2), N'В обработке'),
        (N'Максим Орлов', CAST('2026-11-08T11:15:00' AS datetime2), N'В обработке'),
        (N'София Фёдорова', CAST('2026-11-09T12:30:00' AS datetime2), N'Новый'),
        (N'Никита Павлов', CAST('2026-11-10T16:00:00' AS datetime2), N'Новый')
    ) AS v(full_name, order_date, order_status)
    JOIN Clients c ON c.full_name = v.full_name;

    -- 6. Состав заказов
    INSERT INTO Order_Items
        (order_id, product_id, quantity, unit_price, unit_cost)
    SELECT
        om.order_id,
        p.product_id,
        v.quantity,
        p.sale_price,
        p.purchase_price
    FROM (VALUES
        (N'Анна Иванова', N'Роза красная', 15),
        (N'Анна Иванова', N'Бумага крафт', 1),

        (N'Мария Петрова', N'Букет Нежность', 1),
        (N'Мария Петрова', N'Открытка', 2),

        (N'Алексей Смирнов', N'Роза белая', 10),
        (N'Алексей Смирнов', N'Лента атласная', 2),

        (N'Елена Соколова', N'Орхидея фаленопсис', 1),
        (N'Елена Соколова', N'Ваза стеклянная', 1),

        (N'Дмитрий Волков', N'Букет Весенний', 1),
        (N'Дмитрий Волков', N'Мягкая игрушка', 1),

        (N'Ольга Морозова', N'Тюльпан микс', 20),
        (N'Ольга Морозова', N'Коробка подарочная', 1),

        (N'Ирина Кузнецова', N'Спатифиллум', 2),
        (N'Ирина Кузнецова', N'Открытка', 1),

        (N'Максим Орлов', N'Букет Комплимент', 1),
        (N'Максим Орлов', N'Роза красная', 5),

        (N'София Фёдорова', N'Фикус', 1),
        (N'София Фёдорова', N'Бумага крафт', 2),

        (N'Никита Павлов', N'Роза белая', 12),
        (N'Никита Павлов', N'Лента атласная', 1)
    ) AS v(full_name, product_name, quantity)
    JOIN Clients c ON c.full_name = v.full_name
    JOIN @OrderMap om ON om.client_id = c.client_id
    JOIN Products p ON p.product_name = v.product_name;

    -- 7. Поступления на склад
    INSERT INTO Stock_Movements
        (product_id, supplier_id, order_id,
         movement_type, quantity, movement_date, reason)
    SELECT
        p.product_id,
        s.supplier_id,
        NULL,
        N'Поступление',
        100,
        CAST('2026-10-31T09:00:00' AS datetime2),
        N'Первоначальное поступление товара'
    FROM Products p
    JOIN Categories c ON c.category_id = p.category_id
    JOIN Suppliers s
        ON s.supplier_name =
            CASE c.category_name
                WHEN N'Срезанные цветы' THEN N'Розовый сад'
                WHEN N'Букеты' THEN N'Оптовый поставщик цветов'
                WHEN N'Комнатные растения' THEN N'Зелёный мир'
                WHEN N'Упаковка' THEN N'Упаковка-Профи'
                WHEN N'Подарки' THEN N'Подарочный мир'
            END;

    -- 8. Продажи со склада по позициям заказов
    INSERT INTO Stock_Movements
        (product_id, supplier_id, order_id,
         movement_type, quantity, movement_date, reason)
    SELECT
        oi.product_id,
        NULL,
        oi.order_id,
        N'Продажа',
        oi.quantity,
        o.order_date,
        NULL
    FROM Order_Items oi
    JOIN Orders o ON o.order_id = oi.order_id;

    -- 9. Оплаты выполненных заказов
    INSERT INTO Payments
        (order_id, payment_date, amount, payment_method, payment_status)
    SELECT
        o.order_id,
        o.order_date,
        SUM(oi.quantity * oi.unit_price),
        CASE
            WHEN o.order_id % 2 = 0 THEN N'Карта'
            ELSE N'Наличные'
        END,
        N'Оплачено'
    FROM Orders o
    JOIN Order_Items oi ON oi.order_id = o.order_id
    WHERE o.order_status = N'Выполнен'
    GROUP BY o.order_id, o.order_date;

    COMMIT TRANSACTION;

    PRINT N'Тестовые данные успешно добавлены.';

END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0
        ROLLBACK TRANSACTION;

    THROW;
END CATCH;
GO