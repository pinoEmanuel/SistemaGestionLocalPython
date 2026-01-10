from pydantic import BaseModel, EmailStr
from typing import Optional

class EmpleadoBase(BaseModel):
    legajo: int
    nombre: str
    apellido: str
    telefono: Optional[str] = None
    activo: bool = True


class EmpleadoCreate(EmpleadoBase):
    nombre: str
    apellido: str
    telefono: str | None = None

    email: EmailStr
    password: str


class EmpleadoRead(EmpleadoBase):
    usuario_id: int

    class Config:
        orm_mode = True