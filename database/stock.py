
from db_connection import get_connection



def get_stock_balance():
    """Получает текущие остатки товаров на складе."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                product_id,
                [Товар] AS product_name,
                [Категория] AS category_name,
                [Остаток] AS stock_balance
            FROM dbo.vw_Stock_Balance
            ORDER BY product_id;
        """)

        return cursor.fetchall()

    finally:
        connection.close()



def get_stock_movements():
    """Получает историю складских операций."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                movement_id,
                product_id,
                supplier_id,
                order_id,
                movement_type,
                quantity,
                movement_date,
                reason
            FROM Stock_Movements
            ORDER BY movement_date DESC;
        """)

        return cursor.fetchall()

    finally:
        connection.close()
