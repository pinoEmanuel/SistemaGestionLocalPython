from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.models.cliente import Cliente
from app.schemas.usuarioSchemas import RolEnum
from app.schemas.clienteSchemas import ClienteCreate
from app.core.security import hashPassword
from app.core.dependencies import getDb, requiereAdmin

from app.core.oauth2 import oauth2_scheme

router = APIRouter(prefix="/clientes", tags=["Clientes"], dependencies=[Depends(oauth2_scheme)])

@router.post("/crearCliente", dependencies=[Depends(requiereAdmin)])
def crearCliente(data: ClienteCreate, db: Session = Depends(getDb)):
    if db.query(Usuario).filter(Usuario.email == data.email).first():
        raise HTTPException(400, "Email ya registrado")
    
    if db.query(Usuario).filter(Cliente.dni == data.dni).first():
        raise HTTPException(400, "Dni ya registrado")
    
    
    usuario = Usuario(
        email = data.email,
        passwordHash = hashPassword(data.password),
        rol = RolEnum.cliente.value,
        activo = True
    )
    db.add(usuario)

    db.flush()

    cliente = Cliente(
        nombre = data.nombre,
        apellido = data.apellido,
        dni = data.dni,
        telefono = data.telefono,
        usuarioId = usuario.id,
        activo = True
    )

    db.add(cliente)
    db.commit()
    db.refresh(cliente)

    return{
        "message": "Cliente y usuario creado correctamente",
        "cliente_id": cliente.id
    }