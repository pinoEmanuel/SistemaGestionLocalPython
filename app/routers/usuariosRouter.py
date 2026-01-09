from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.usuario import Usuario
from app.schemas.usuarioSchemas import UsuarioCreate, UsuarioRead
from app.core.security import hashPassword

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


def getDb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=UsuarioRead)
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
