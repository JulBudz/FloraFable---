
from db_connection import get_connection


def get_all_clients():
    """Получает список всех клиентов."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                client_id,
                full_name,
                phone,
                email,
                address
            FROM Clients
            ORDER BY client_id;
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_client_by_id(client_id):
    """Получает информацию о клиенте по идентификатору."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                client_id,
                full_name,
                phone,
                email,
                address
            FROM Clients
            WHERE client_id = ?;
        """, client_id)

        return cursor.fetchone()

    finally:
        connection.close()


def add_client(full_name, phone, email, address):
    """Добавляет клиента и возвращает его ID."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO Clients (
                full_name,
                phone,
                email,
                address
            )
            OUTPUT INSERTED.client_id
            VALUES (?, ?, ?, ?);
        """, full_name, phone, email, address)

        result = cursor.fetchone()

        if result is None:
            raise RuntimeError("Не удалось получить ID нового клиента.")

        client_id = result[0]

        connection.commit()

        return client_id

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def update_client(client_id, full_name, phone, email, address):
    """Изменяет данные существующего клиента."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE Clients
            SET
                full_name = ?,
                phone = ?,
                email = ?,
                address = ?
            WHERE client_id = ?;
        """, full_name, phone, email, address, client_id)

        if cursor.rowcount == 0:
            raise ValueError("Клиент не найден.")

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_client(client_id):
    """Удаляет клиента, если у него нет связанных заказов."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM Clients
            WHERE client_id = ?;
        """, client_id)

        if cursor.rowcount == 0:
            raise ValueError("Клиент не найден.")

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
