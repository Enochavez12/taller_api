from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.cliente_schema import ClienteCreate
from app.services import cliente_service
from app.config.db import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/registrar")
def registrar(cliente: ClienteCreate, db: Session = Depends(get_db)):
    return cliente_service.registrar_cliente(db, cliente)


@router.get("/clientes")
def listar(db: Session = Depends(get_db)):
    return cliente_service.listar_clientes(db)