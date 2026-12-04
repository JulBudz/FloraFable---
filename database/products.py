
from db_connection import get_connection


def get_all_products():
    """Получает список товаров с названиями категорий."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                p.product_id,
                p.product_name,
                c.category_name,
                p.sale_price,
                p.purchase_price
            FROM Products AS p
            INNER JOIN Categories AS c
                ON p.category_id = c.category_id
            ORDER BY p.product_id;
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_product_by_id(product_id):
    """Получает информацию о конкретном товаре."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                product_id,
                product_name,
                category_id,
                sale_price,
                purchase_price
            FROM Products
            WHERE product_id = ?;
        """, product_id)

        return cursor.fetchone()

    finally:
        connection.close()


def get_all_categories():
    """Получает список категорий для выбора при создании товара."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT category_id, category_name
            FROM Categories
            ORDER BY category_name;
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def add_product(product_name, category_id, sale_price, purchase_price):
    """Добавляет новый товар."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO Products (
                product_name,
                category_id,
                sale_price,
                purchase_price
            )
            VALUES (?, ?, ?, ?);
        """, product_name, category_id, sale_price, purchase_price)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def update_product(
    product_id,
    product_name,
    category_id,
    sale_price,
    purchase_price
):
    """Изменяет информацию о товаре."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE Products
            SET
                product_name = ?,
                category_id = ?,
                sale_price = ?,
                purchase_price = ?
            WHERE product_id = ?;
        """,
        product_name,
        category_id,
        sale_price,
        purchase_price,
        product_id)

        if cursor.rowcount == 0:
            raise ValueError("Товар не найден.")

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_product(product_id):
    """Удаляет товар, если на него нет зависимых записей."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM Products
            WHERE product_id = ?;
        """, product_id)

        if cursor.rowcount == 0:
            raise ValueError("Товар не найден.")

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
