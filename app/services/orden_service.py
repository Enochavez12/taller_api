from app.repository.orden_repo import guardar_orden, listar_ordenes

def crear_orden(orden):
    return guardar_orden(orden)

def obtener_ordenes():
    return listar_ordenes()