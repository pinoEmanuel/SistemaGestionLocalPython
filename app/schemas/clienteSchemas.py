from pydantic import BaseModel, EmailStr
from typing import Optional

class ClienteBase(BaseModel):
    nombre: str
    apellido: str
    dni: str
    telefono: Optional[str] = None
    activo: bool = True

class ClienteCreate(ClienteBase):
    nombre: str
    apellido: str
    dni: int
    telefono: str | None = None

    email: EmailStr
    password: str

class ClienteRead(ClienteBase):
    id: int
    usuarioId: int

    class Config:
        orm_mode = True