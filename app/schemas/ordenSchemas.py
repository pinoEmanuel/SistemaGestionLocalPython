from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum


class EstadoOrdenEnum(str, Enum):
    pendiente = "pendiente"
    enProceso = "enProceso"
    completada = "completada"


class OrdenBase(BaseModel):
    descripcion: str
    estado: EstadoOrdenEnum = EstadoOrdenEnum.pendiente
    activo: bool = True


class OrdenCreate(OrdenBase):
    clienteId: int
    empleadoId: Optional[int] = None


class OrdenRead(OrdenBase):
    id: int
    fechaCreacion: datetime
    fechaCierre: Optional[datetime]
    clienteId: int
    empleadoId: Optional[int]

    class Config:
        orm_mode = True
