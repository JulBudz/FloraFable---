
from db_connection import get_connection


def get_all_orders():
    """Получает список заказов вместе с именами клиентов."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                o.order_id,
                c.full_name,
                o.order_date,
                o.order_status
            FROM Orders AS o
            INNER JOIN Clients AS c
                ON o.client_id = c.client_id
            ORDER BY o.order_id DESC;
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_order_items(order_id):
    """Получает состав конкретного заказа."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                oi.item_id,
                p.product_name,
                oi.quantity,
                oi.unit_price,
                oi.unit_cost
            FROM Order_Items AS oi
            INNER JOIN Products AS p
                ON oi.product_id = p.product_id
            WHERE oi.order_id = ?
            ORDER BY oi.item_id;
        """, order_id)

        return cursor.fetchall()

    finally:
        connection.close()


def get_order_by_id(order_id):
    """Получает информацию о конкретном заказе."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                o.order_id,
                c.full_name,
                o.order_date,
                o.order_status
            FROM Orders AS o
            INNER JOIN Clients AS c
                ON o.client_id = c.client_id
            WHERE o.order_id = ?;
        """, order_id)

        return cursor.fetchone()

    finally:
        connection.close()


def start_order_processing(order_id):
    """Переводит новый заказ в статус 'В обработке'."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE Orders
            SET order_status = N'В обработке'
            WHERE order_id = ?
              AND order_status = N'Новый';
        """, order_id)

        if cursor.rowcount == 0:
            raise ValueError(
                "Заказ не найден или его нельзя перевести в обработку. "
                "Проверьте текущий статус."
            )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def complete_order(order_id):
    """Завершает заказ через хранимую процедуру SQL Server."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "EXEC dbo.usp_CompleteOrder @OrderID = ?;",
            order_id
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()



def create_order(client_id, items):
    """
    Создаёт заказ через хранимую процедуру SQL Server.

    items — список кортежей:
    [(product_id, quantity), ...]
    """

    if not items:
        raise ValueError("Добавьте хотя бы один товар.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        placeholders = ", ".join(["(?, ?)"] * len(items))

        sql = f"""
            SET NOCOUNT ON;

            DECLARE @Items dbo.OrderItemType;

            INSERT INTO @Items (product_id, quantity)
            VALUES {placeholders};

            EXEC dbo.usp_CreateOrder
                @ClientID = ?,
                @Items = @Items;
        """

        parameters = []

        for product_id, quantity in items:
            product_id = int(product_id)
            quantity = int(quantity)

            if quantity <= 0:
                raise ValueError(
                    "Количество товара должно быть больше нуля."
                )

            parameters.extend([product_id, quantity])

        parameters.append(int(client_id))

        cursor.execute(sql, parameters)

        # Перебираем результаты, если процедура их возвращает.
        result = None

        while True:
            if cursor.description is not None:
                result = cursor.fetchone()
                break

            if not cursor.nextset():
                break

        connection.commit()

        return result

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
