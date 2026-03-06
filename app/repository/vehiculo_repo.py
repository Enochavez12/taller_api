from app.config.db import get_connection

def crear_vehiculo(vehiculo):
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO vehiculo (cliente_id,marca,modelo,placa) VALUES (%s,%s,%s,%s)"
    cursor.execute(sql,(vehiculo.cliente_id,vehiculo.marca,vehiculo.modelo,vehiculo.placa))

    conn.commit()
    conn.close()