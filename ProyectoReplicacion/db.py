import mysql.connector

HOST = "localhost"
USER = "root"
PASSWORD = "Coloque su contraseña profesora"


def conectar_maestro():
    return mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database="maestro"
    )


def conectar_esclavo():
    return mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database="esclavo"
    )


def probar_maestro():
    try:
        conn = conectar_maestro()
        conn.close()
        return True
    except:
        return False


def probar_esclavo():
    try:
        conn = conectar_esclavo()
        conn.close()
        return True
    except:
        return False