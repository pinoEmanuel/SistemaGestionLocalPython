from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from app.database import Base
from sqlalchemy.orm import relationship


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    apellido = Column(String, nullable=False)
    dni = Column(Integer, unique=True, nullable=False)
    telefono = Column(String)
    activo = Column(Boolean, default=True)

    usuarioId = Column(Integer, ForeignKey("usuarios.id"), unique=True)
    usuario = relationship("Usuario", back_populates="cliente")

    ordenes = relationship("Orden", back_populates="cliente")