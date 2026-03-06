import app.repository.cliente_repo as cliente_repo

def registrar_cliente(db, cliente):
    return cliente_repo.crear_cliente(db, cliente)

def listar_clientes(db):
    return cliente_repo.obtener_clientes(db)