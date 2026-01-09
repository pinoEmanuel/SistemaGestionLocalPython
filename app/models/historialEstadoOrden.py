from sqlalchemy import Column, Integer, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum

class EstadoEnum(enum.Enum):
    pendiente = "pendiente"
    enProceso = "enProceso"
    completada = "completada"


class HistorialEstadoOrden(Base):
    __tablename__ = "historialEstadoOrden"

    id = Column(Integer, primary_key=True, index=True)
    estadoAnterior = Column(Enum(EstadoEnum))
    estadoNuevo = Column(Enum(EstadoEnum))
    fechaCambio = Column(DateTime, default=datetime.utcnow)

    ordenId = Column(Integer, ForeignKey("ordenes.id"))
    usuarioId = Column(Integer, ForeignKey("usuarios.id"))

    orden = relationship("Orden", back_populates="historialEstados")
    usuario = relationship("Usuario")