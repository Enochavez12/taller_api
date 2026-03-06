from pydantic import BaseModel

class Cliente(BaseModel):
    nombre: str
    telefono: str

class Vehiculo(BaseModel):
    placa: str
    modelo: str

class Orden(BaseModel):
    descripcion: str

class TallerRegistro(BaseModel):
    cliente: Cliente
    vehiculo: Vehiculo
    orden: Orden