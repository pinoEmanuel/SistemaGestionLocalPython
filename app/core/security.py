from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt

SECRETKEY = "superSecretCambiarEnProduccion"
ALGORITHM = "HS256"
ACCESSTOKENEXPIREMINUTES = 60

pwdContext = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hashPassword(password: str) -> str:
    return pwdContext.hash(password)

def verificarPassword(plainPassword: str, hashedPassword: str) -> bool:
    return pwdContext.verify(plainPassword, hashedPassword)

def crearAccessToken(data: dict, expiresDelta: timedelta | None = None):
    toEncode = data.copy()
    expire = datetime.utcnow() + (expiresDelta or timedelta(minutes=ACCESSTOKENEXPIREMINUTES))

    toEncode.update({"exp": expire})
    
    return jwt.encode(toEncode, SECRETKEY, algorithm=ALGORITHM)