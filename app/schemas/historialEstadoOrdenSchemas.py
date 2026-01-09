from pydantic import BaseModel
from datetime import datetime
from enum import Enum


class EstadoEnum(str, Enum):
    pendiente = "pendiente"
    enProceso = "enProceso"
    completada = "completada"


class HistorialEstadoOrdenRead(BaseModel):
    id: int
    estado_anterior: EstadoEnum
    estado_nuevo: EstadoEnum
    fecha_cambio: datetime
    orden_id: int
    usuario_id: int

    class Config:
        orm_mode = True
