from sqlalchemy import Column, Integer, String, Boolean, Enum
from app.database import Base
import enum
from sqlalchemy.orm import relationship

class RolEnum(enum.Enum):
    admin = "admin"
    empleado = "empleado"
    cliente = "cliente"

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    passwordHash = Column(String, nullable=False)
    rol = Column(String, nullable=False)
    activo = Column(Boolean, default=True)

    cliente = relationship("Cliente", back_populates="usuario", uselist=False)
    empleado = relationship("Empleado", back_populates="usuario", uselist=False)

    