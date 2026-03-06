from sqlalchemy import Column, Integer, String
from app.config.db import Base

class Cliente(Base):
    __tablename__ = "cliente"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    telefono = Column(String(20))
    email = Column(String(100))