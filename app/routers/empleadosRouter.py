from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.models.empleado import Empleado
from app.schemas.usuarioSchemas import RolEnum
from app.schemas.empleadoSchemas import EmpleadoCreate
from app.core.security import hashPassword
from app.core.dependencies import getDb, requiereAdmin

from app.core.oauth2 import oauth2_scheme

router = APIRouter(prefix="/empleados", tags=["Empleados"], dependencies=[Depends(oauth2_scheme)])

@router.post("/CrearEmpleado", status_code=201, dependencies=[Depends(requiereAdmin)])
def crearEmpleado(data: EmpleadoCreate, db: Session = Depends(getDb)):
    if db.query(Usuario).filter(Usuario.email == data.email).first():
        raise HTTPException(400, "Email ya registrado")
    
    usuario = Usuario(
        email = data.email,
        passwordHash= hashPassword(data.password),
        rol = RolEnum.empleado.value,
        activo = True
    )
    db.add(usuario)
    db.flush()

    empleado = Empleado(
        nombre = data.nombre,
        apellido = data.apellido,
        telefono = data.telefono,
        usuarioId = usuario.id,
        activo = True
    )
    db.add(empleado)
    db.commit()
    db.refresh(empleado)

    return {
        "message": "Empleado creado correctamente con su usuario.",
        "empleado_id": empleado.legajo
    }