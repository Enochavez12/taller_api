from app.db import get_connection

def guardar_orden(orden):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO orden(nombre, telefono, marca, modelo, placa)
    VALUES (%s,%s,%s,%s,%s)
    """

    valores = (
        orden.nombre,
        orden.telefono,
        orden.marca,
        orden.modelo,
        orden.placa
    )

    cursor.execute(sql, valores)
    conn.commit()

    return {"mensaje": "Orden registrada"}

def listar_ordenes():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM orden")
    return cursor.fetchall()