from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.usuario import Usuario
from app.schemas.auth import LoginRequest, Token
from app.core.security import verificarPassword, crearAccessToken

router = APIRouter(prefix="/auth", tags=["Auth"])

def getDb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/login", response_model=Token)
def login(data: LoginRequest, db: Session = Depends(getDb)):
    user = db.query(Usuario).filter(Usuario.email == data.email).first()

    if not user or not verificarPassword(data.password, user.passwordHash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales invalidas",
        )
    
    token = crearAccessToken(
        {"sub": str(user.id), "rol": user.rol}
    )

    return {"accessToken": token,
            "tokenType": "bearer"}