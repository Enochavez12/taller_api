from pydantic import BaseModel

class Vehiculo(BaseModel):
    cliente_id: int
    marca: str
    modelo: str
    placa: str