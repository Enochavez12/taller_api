from sqlalchemy.orm import Session
from app.models.cliente_model import Cliente

def crear_cliente(db: Session, cliente):
    nuevo = Cliente(
        nombre=cliente.nombre,
        telefono=cliente.telefono,
        email=cliente.email
    )

    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)

    return nuevo


def obtener_clientes(db: Session):
    return db.query(Cliente).all()