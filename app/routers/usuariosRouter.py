from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.usuario import Usuario
from app.schemas.usuarioSchemas import UsuarioCreate, UsuarioRead
from app.core.security import hashPassword
from app.core.dependencies import getDb, requiereAdmin, ObtenerUsuarioActual

from fastapi import Request
from app.core.oauth2 import oauth2_scheme

router = APIRouter(prefix="/usuarios", tags=["Usuarios"], dependencies=[Depends(oauth2_scheme)])



@router.post("/crearUsuario", response_model=UsuarioRead, dependencies=[Depends(requiereAdmin)])
def crearUsuario(data: UsuarioCreate, db: Session = Depends(getDb)):
    usuario = db.query(Usuario).filter(Usuario.email == data.email).first()
    if usuario:
        raise HTTPException(status_code=400, detail="Email ya registrado")

    user = Usuario(
        email=data.email,
        passwordHash=hashPassword(data.password),
        rol=data.rol.value,
        activo=True,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user

@router.get("/obtenerTodosUsuarios", dependencies=[Depends(requiereAdmin)])
def obtenerTodosUsuarios(db: Session = Depends(getDb), user = Depends(ObtenerUsuarioActual)):
    usuarios = db.query(Usuario).all()

    return {"Usuarios: ": usuarios}




@router.get("/me", dependencies=[Depends(oauth2_scheme)])
def getMe(user = Depends(ObtenerUsuarioActual)):
    return user.email

@router.get("/debug-headers", dependencies=[Depends(oauth2_scheme)])
def debugHeaders(request: Request):
    return dict(request.headers)