from fastapi import APIRouter
from app.schemas.orden_schema import OrdenCreate
from app.services.orden_service import crear_orden, obtener_ordenes

router = APIRouter()

@router.post("/orden")
def registrar_orden(orden: OrdenCreate):
    return crear_orden(orden)

@router.get("/orden")
def listar_ordenes():
    return obtener_ordenes()