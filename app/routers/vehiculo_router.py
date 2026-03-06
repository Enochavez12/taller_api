from fastapi import APIRouter
from app.schemas.vehiculo_schema import VehiculoCreate

router = APIRouter(prefix="/api/v1/vehiculos", tags=["Vehiculos"])

@router.post("/")
def crear_vehiculo(vehiculo: VehiculoCreate):
    return {"mensaje": "Vehiculo creado"}