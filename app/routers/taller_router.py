from fastapi import APIRouter
from app.schemas.taller_schema import TallerRegistro

router = APIRouter(prefix="/api/v1/taller", tags=["Taller"])

@router.post("/registrar")
def registrar_todo(data: TallerRegistro):

    cliente = data.cliente
    vehiculo = data.vehiculo
    orden = data.orden

    return {
        "mensaje": "Registro completo",
        "cliente": cliente,
        "vehiculo": vehiculo,
        "orden": orden
    }