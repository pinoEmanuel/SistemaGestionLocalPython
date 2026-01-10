from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.usuario import Usuario
from app.schemas.auth import Token
from app.core.security import verificarPassword, crearAccessToken
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(prefix="/auth", tags=["Auth"])

def getDb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/login", response_model=Token)
def login(
    formData: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(getDb)):

    user = db.query(Usuario).filter(Usuario.email == formData.username).first()

    if not user or not verificarPassword(formData.password, user.passwordHash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales invalidas",
        )
    
    acces_token = crearAccessToken(
        data={"sub": str(user.id), "rol": user.rol}
    )

    return {"access_token": acces_token,
            "token_type": "bearer"}