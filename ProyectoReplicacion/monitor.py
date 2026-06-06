from db import *
from datetime import datetime

esclavo_activo = True

logs = []


def registrar_log(evento):

    hora = datetime.now().strftime("%H:%M:%S")

    logs.append(
        f"[{hora}] {evento}"
    )

    if len(logs) > 100:
        logs.pop(0)


def obtener_logs():
    return logs


def contar_maestro():

    try:
        conn = conectar_maestro()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM productos"
        )

        total = cursor.fetchone()[0]

        conn.close()

        return total

    except:
        return 0


def contar_esclavo():

    if not esclavo_activo:
        return 0

    try:
        conn = conectar_esclavo()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM productos"
        )

        total = cursor.fetchone()[0]

        conn.close()

        return total

    except:
        return 0


def obtener_maestro():

    conn = conectar_maestro()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM productos"
    )

    datos = cursor.fetchall()

    conn.close()

    return datos


def obtener_esclavo():

    if not esclavo_activo:
        return []

    conn = conectar_esclavo()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM productos"
    )

    datos = cursor.fetchall()

    conn.close()

    return datos


def agregar_producto(nombre, precio, stock):

    conn = conectar_maestro()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO productos(nombre,precio,stock)
        VALUES(%s,%s,%s)
        """,
        (nombre, precio, stock)
    )

    conn.commit()

    conn.close()

    registrar_log(
        f"INSERT realizado en MAESTRO -> {nombre}"
    )


def sincronizar():

    global esclavo_activo

    if not esclavo_activo:

        registrar_log(
            "ERROR: Esclavo desconectado"
        )

        return False

    maestro = conectar_maestro()
    esclavo = conectar_esclavo()

    curM = maestro.cursor()
    curS = esclavo.cursor()

    curM.execute(
        "SELECT * FROM productos"
    )

    datos = curM.fetchall()

    curS.execute(
        "DELETE FROM productos"
    )

    for fila in datos:

        curS.execute(
            """
            INSERT INTO productos
            VALUES(%s,%s,%s,%s)
            """,
            fila
        )

    esclavo.commit()

    maestro.close()
    esclavo.close()

    registrar_log(
        f"Sincronización completada ({len(datos)} registros)"
    )

    return True


def verificar_integridad():

    m = contar_maestro()
    e = contar_esclavo()

    return m == e


def desconectar_esclavo():

    global esclavo_activo

    esclavo_activo = False

    registrar_log(
        "Nodo ESCLAVO desconectado"
    )


def reconectar_esclavo():

    global esclavo_activo

    esclavo_activo = True

    registrar_log(
        "Nodo ESCLAVO reconectado"
    )