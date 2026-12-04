# -*- coding: utf-8 -*-
import pyodbc


SERVER = r"localhost\SQLEXPRESS"
DATABASE = "FloraFable"
DRIVER = "ODBC Driver 18 for SQL Server"


def get_connection():
    connection_string = (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    return pyodbc.connect(connection_string)


if __name__ == "__main__":
    try:
        connection = get_connection()
        print("Подключение к FloraFable успешно!")

        cursor = connection.cursor()
        cursor.execute("SELECT DB_NAME()")

        print("База данных:", cursor.fetchone()[0])

        connection.close()

    except pyodbc.Error as error:
        print("Ошибка подключения:", error)

