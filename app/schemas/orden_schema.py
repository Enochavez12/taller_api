from pydantic import BaseModel

class OrdenCreate(BaseModel):
    nombre: str
    telefono: str
    marca: str
    modelo: str
    placa: str