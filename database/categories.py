
from db_connection import get_connection


def get_all_categories():
    """Получает список всех категорий товаров."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                category_id,
                category_name,
                description
            FROM Categories
            ORDER BY category_id;
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_category_by_id(category_id):
    """Получает категорию по её идентификатору."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                category_id,
                category_name,
                description
            FROM Categories
            WHERE category_id = ?;
        """, category_id)

        return cursor.fetchone()

    finally:
        connection.close()


def add_category(category_name, description):
    """Добавляет новую категорию."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO Categories (
                category_name,
                description
            )
            VALUES (?, ?);
        """, category_name, description)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def update_category(category_id, category_name, description):
    """Изменяет существующую категорию."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE Categories
            SET
                category_name = ?,
                description = ?
            WHERE category_id = ?;
        """, category_name, description, category_id)

        if cursor.rowcount == 0:
            raise ValueError("Категория не найдена.")

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_category(category_id):
    """Удаляет категорию, если она не используется товарами."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM Categories
            WHERE category_id = ?;
        """, category_id)

        if cursor.rowcount == 0:
            raise ValueError("Категория не найдена.")

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
