from pydantic import BaseModel
from typing import Optional

class EmpleadoBase(BaseModel):
    legajo: int
    nombre: str
    apellido: str
    telefono: Optional[str] = None
    activo: bool = True


class EmpleadoCreate(EmpleadoBase):
    usuario_id: int


class EmpleadoRead(EmpleadoBase):
    usuario_id: int

    class Config:
        orm_mode = True