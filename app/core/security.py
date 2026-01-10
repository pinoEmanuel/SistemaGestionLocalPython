from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRETKEY: str = "superSecretCambiarEnProduccion"
    ALGORITHM: str = "HS256"
    ACCESSTOKENEXPIREMINUTES: int = 60

    class Config:
        env_file = ".env"

settings = Settings()



pwdContext = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hashPassword(password: str) -> str:
    return pwdContext.hash(password)

def verificarPassword(password: str, hashedPassword: str) -> bool:
    return pwdContext.verify(password, hashedPassword)

def crearAccessToken(data: dict, expiresDelta: timedelta | None = None):
    toEncode = data.copy()
    expire = datetime.utcnow() + (expiresDelta or timedelta(minutes=settings.ACCESSTOKENEXPIREMINUTES))

    toEncode.update({"exp": expire})
    
    return jwt.encode(toEncode, settings.SECRETKEY, algorithm=settings.ALGORITHM)