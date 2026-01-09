from pydantic import BaseModel
from typing import Optional

class ClienteBase(BaseModel):
    nombre: str
    apellido: str
    dni: str
    telefono: Optional[str] = None
    activo: bool = True

class ClienteCreate(ClienteBase):
    usuarioId: int

class ClienteRead(ClienteBase):
    id: int
    usuarioId: int

    class Config:
        orm_mode = True