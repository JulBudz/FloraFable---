
USE FloraFable;
GO

-- 1. Категории товаров
CREATE TABLE Categories (
    category_id INT IDENTITY(1,1) PRIMARY KEY,
    category_name NVARCHAR(100) NOT NULL UNIQUE,
    description NVARCHAR(500)
);
GO

-- 2. Товары
CREATE TABLE Products (
    product_id INT IDENTITY(1,1) PRIMARY KEY,
    category_id INT NOT NULL,
    product_name NVARCHAR(150) NOT NULL,
    sale_price DECIMAL(10,2) NOT NULL,
    purchase_price DECIMAL(10,2) NOT NULL,
    
    CONSTRAINT FK_Products_Categories
        FOREIGN KEY (category_id)
        REFERENCES Categories(category_id),

    CONSTRAINT CK_Products_SalePrice
        CHECK (sale_price >= 0),

    CONSTRAINT CK_Products_PurchasePrice
        CHECK (purchase_price >= 0)
);
GO

-- 3. Клиенты
CREATE TABLE Clients (
    client_id INT IDENTITY(1,1) PRIMARY KEY,
    full_name NVARCHAR(150) NOT NULL,
    phone NVARCHAR(20) NOT NULL,
    email NVARCHAR(150),
    address NVARCHAR(250)
);
GO

-- 4. Поставщики
CREATE TABLE Suppliers (
    supplier_id INT IDENTITY(1,1) PRIMARY KEY,
    supplier_name NVARCHAR(150) NOT NULL,
    phone NVARCHAR(20),
    email NVARCHAR(150),
    address NVARCHAR(250)
);
GO

-- 5. Заказы
CREATE TABLE Orders (
    order_id INT IDENTITY(1,1) PRIMARY KEY,
    client_id INT NOT NULL,
    order_date DATETIME2 NOT NULL DEFAULT SYSDATETIME(),
    order_status NVARCHAR(30) NOT NULL DEFAULT N'Новый',

    CONSTRAINT FK_Orders_Clients
        FOREIGN KEY (client_id)
        REFERENCES Clients(client_id),

    CONSTRAINT CK_Orders_Status
        CHECK (order_status IN (
            N'Новый',
            N'В обработке',
            N'Выполнен',
            N'Отменён'
        ))
);
GO

-- 6. Состав заказов
CREATE TABLE Order_Items (
    item_id INT IDENTITY(1,1) PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    unit_cost DECIMAL(10,2) NOT NULL,

    CONSTRAINT FK_OrderItems_Orders
        FOREIGN KEY (order_id)
        REFERENCES Orders(order_id),

    CONSTRAINT FK_OrderItems_Products
        FOREIGN KEY (product_id)
        REFERENCES Products(product_id),

    CONSTRAINT CK_OrderItems_Quantity
        CHECK (quantity > 0),

    CONSTRAINT CK_OrderItems_UnitPrice
        CHECK (unit_price >= 0),

    CONSTRAINT CK_OrderItems_UnitCost
        CHECK (unit_cost >= 0),

    CONSTRAINT UQ_OrderItems_OrderProduct
        UNIQUE (order_id, product_id)
);
GO

-- 7. Складские операции
CREATE TABLE Stock_Movements (
    movement_id INT IDENTITY(1,1) PRIMARY KEY,
    product_id INT NOT NULL,
    supplier_id INT NULL,
    order_id INT NULL,
    movement_type NVARCHAR(20) NOT NULL,
    quantity INT NOT NULL,
    movement_date DATETIME2 NOT NULL DEFAULT SYSDATETIME(),
    reason NVARCHAR(300),

    CONSTRAINT FK_Movements_Products
        FOREIGN KEY (product_id)
        REFERENCES Products(product_id),

    CONSTRAINT FK_Movements_Suppliers
        FOREIGN KEY (supplier_id)
        REFERENCES Suppliers(supplier_id),

    CONSTRAINT FK_Movements_Orders
        FOREIGN KEY (order_id)
        REFERENCES Orders(order_id),

    CONSTRAINT CK_Movements_Type
        CHECK (movement_type IN (
            N'Поступление',
            N'Продажа',
            N'Списание'
        )),

    CONSTRAINT CK_Movements_Quantity
        CHECK (quantity > 0),

    CONSTRAINT CK_Movements_References
        CHECK (
            (movement_type = N'Поступление'
                AND supplier_id IS NOT NULL
                AND order_id IS NULL)
            OR
            (movement_type = N'Продажа'
                AND supplier_id IS NULL
                AND order_id IS NOT NULL)
            OR
            (movement_type = N'Списание'
                AND supplier_id IS NULL
                AND order_id IS NULL
                AND reason IS NOT NULL)
        )
);
GO

-- 8. Оплаты
CREATE TABLE Payments (
    payment_id INT IDENTITY(1,1) PRIMARY KEY,
    order_id INT NOT NULL UNIQUE,
    payment_date DATETIME2,
    amount DECIMAL(10,2) NOT NULL,
    payment_method NVARCHAR(50) NOT NULL,
    payment_status NVARCHAR(30) NOT NULL DEFAULT N'Ожидает оплаты',

    CONSTRAINT FK_Payments_Orders
        FOREIGN KEY (order_id)
        REFERENCES Orders(order_id),

    CONSTRAINT CK_Payments_Amount
        CHECK (amount >= 0),

    CONSTRAINT CK_Payments_Status
        CHECK (payment_status IN (
            N'Ожидает оплаты',
            N'Оплачено',
            N'Возвращено'
        ))
);
GO

-- Индексы для часто используемых связей
CREATE INDEX IX_Products_Category
    ON Products(category_id);

CREATE INDEX IX_Orders_Client
    ON Orders(client_id);

CREATE INDEX IX_OrderItems_Product
    ON Order_Items(product_id);

CREATE INDEX IX_Movements_Product
    ON Stock_Movements(product_id);

CREATE INDEX IX_Movements_Date
    ON Stock_Movements(movement_date);
GO

PRINT N'Структура базы данных FloraFable успешно создана!';
GO
