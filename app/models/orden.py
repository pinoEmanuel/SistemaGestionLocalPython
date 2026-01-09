from sqlalchemy import Column, Integer, String, DateTime, Boolean, Enum, ForeignKey
from app.database import Base
import enum
from sqlalchemy.orm import relationship
from datetime import datetime

class EstadoOrdenEnum(enum.Enum):
    pendiente = "pendiente"
    enProceso = "enProceso"
    completada = "completada"

class Orden(Base):
    __tablename__ = "ordenes"

    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(String, nullable=False)
    estado = Column(Enum(EstadoOrdenEnum), default=EstadoOrdenEnum.pendiente)
    fechaCreacion = Column(DateTime, default=datetime.utcnow)
    fechaCierre = Column(DateTime, nullable=True)
    activo = Column(Boolean, default=True)

    clienteId = Column(Integer, ForeignKey("clientes.id"))
    empleadoId = Column(Integer, ForeignKey("empleados.legajo"), nullable=True)

    cliente = relationship("Cliente", back_populates="ordenes")
    empleado = relationship("Empleado", back_populates="ordenes")

    historialEstados = relationship("HistorialEstadoOrden", back_populates="orden")
    