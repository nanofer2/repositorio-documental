
import os
import pymysql

from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()


def obtener_conexion():
    """
    Establece y retorna una conexión a MySQL.
    """

    try:
        conexion = pymysql.connect(
            host=os.getenv("MYSQL_ADDON_HOST"),
            database=os.getenv("MYSQL_ADDON_DB"),
            user=os.getenv("MYSQL_ADDON_USER"),
            password=os.getenv("MYSQL_ADDON_PASSWORD"),
            port=int(os.getenv("MYSQL_ADDON_PORT")),
            connect_timeout=15,  # 👈 Corregido: PyMySQL usa 'connect_timeout'
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False
        )

        return conexion

    except pymysql.MySQLError as error:
        print(f"Error al conectar con MySQL: {error}")
        raise


def probar_conexion():
    """
    Verifica que exista conexión con la base de datos.
    """

    conexion = None

    try:
        conexion = obtener_conexion()

        with conexion.cursor() as cursor:
            cursor.execute("SELECT VERSION() AS version_mysql")
            resultado = cursor.fetchone()

        print("Conexión exitosa con MySQL")
        print(f"Versión: {resultado['version_mysql']}")

        return True

    except pymysql.MySQLError as error:
        print(f"No fue posible conectar con MySQL: {error}")
        return False

    finally:
        if conexion:
            conexion.close()


if __name__ == "__main__":
    probar_conexion()
