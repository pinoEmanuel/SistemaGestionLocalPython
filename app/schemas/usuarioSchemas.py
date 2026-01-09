from pydantic import BaseModel, EmailStr
from enum import Enum

class RolEnum(str, Enum):
    admin = "admin"
    empleado = "empleado"
    cliente = "cliente"

class UsuarioBase(BaseModel):
    email: EmailStr
    rol: RolEnum
    activo: bool = True

class UsuarioCreate(UsuarioBase):
    password: str

class UsuarioRead(UsuarioBase):
    id: int

    class Config:
        orm_mode = True