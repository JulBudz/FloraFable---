
from db_connection import get_connection


def get_all_payments():
    """Получает список всех оплат."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                p.payment_id,
                p.order_id,
                c.full_name,
                p.payment_date,
                p.amount,
                p.payment_method,
                p.payment_status
            FROM Payments AS p
            INNER JOIN Orders AS o
                ON p.order_id = o.order_id
            INNER JOIN Clients AS c
                ON o.client_id = c.client_id
            ORDER BY p.payment_id DESC;
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_payment_by_order(order_id):
    """Получает информацию об оплате конкретного заказа."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                payment_id,
                order_id,
                payment_date,
                amount,
                payment_method,
                payment_status
            FROM Payments
            WHERE order_id = ?;
        """, order_id)

        return cursor.fetchone()

    finally:
        connection.close()

def add_payment(order_id, payment_method):
    """Регистрирует оплату выполненного заказа."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                o.order_status,
                COALESCE(SUM(oi.quantity * oi.unit_price), 0)
            FROM Orders AS o
            LEFT JOIN Order_Items AS oi
                ON o.order_id = oi.order_id
            WHERE o.order_id = ?
            GROUP BY o.order_status;
        """, order_id)

        order = cursor.fetchone()

        if order is None:
            raise ValueError("Заказ не найден.")

        if order.order_status != "Выполнен":
            raise ValueError(
                "Оплатить можно только выполненный заказ."
            )

        amount = order[1]

        if amount <= 0:
            raise ValueError("Сумма заказа должна быть больше нуля.")

        cursor.execute("""
            IF EXISTS (
                SELECT 1
                FROM Payments
                WHERE order_id = ?
            )
            BEGIN
                THROW 50010, N'Для этого заказа уже зарегистрирована оплата.', 1;
            END;

            INSERT INTO Payments (
                order_id,
                payment_date,
                amount,
                payment_method,
                payment_status
            )
            VALUES (
                ?,
                SYSDATETIME(),
                ?,
                ?,
                N'Оплачено'
            );
        """, order_id, order_id, amount, payment_method)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_unpaid_completed_orders():
    """Получает выполненные заказы без зарегистрированной оплаты."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                o.order_id,
                c.full_name,
                SUM(oi.quantity * oi.unit_price) AS total
            FROM Orders AS o
            INNER JOIN Clients AS c
                ON o.client_id = c.client_id
            INNER JOIN Order_Items AS oi
                ON o.order_id = oi.order_id
            LEFT JOIN Payments AS p
                ON o.order_id = p.order_id
            WHERE o.order_status = N'Выполнен'
              AND p.payment_id IS NULL
            GROUP BY o.order_id, c.full_name
            ORDER BY o.order_id DESC;
        """)

        return cursor.fetchall()

    finally:
        connection.close()
