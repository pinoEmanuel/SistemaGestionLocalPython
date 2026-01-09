from fastapi import Depends, HTTPException, status
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.usuario import Usuario
from app.core.security import SECRETKEY, ALGORITHM
from app.core.oauth2 import oauth2_scheme

def getDb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def ObtenerUsuarioActual(
        token: str = Depends(oauth2_scheme),
        db: Session = Depends(getDb),
):
    credentialsException = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No autenticado",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRETKEY, algorithms=[ALGORITHM])
        userId: str = payload.get("sub")
        if userId is None:
            raise credentialsException
    except JWTError:
        raise credentialsException
    
    user = db.query(Usuario).get(int(userId))
    if not user or not user.activo:
        raise credentialsException
    
    return user
