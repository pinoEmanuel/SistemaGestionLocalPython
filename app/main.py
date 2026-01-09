from fastapi import FastAPI
from app.database import engine
from app.models import Base
from app.routers import auth, usuariosRouter

app = FastAPI(title="Sistema de Gestión de Servicios")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(usuariosRouter.router)

@app.get("/")
def read_root():
    return {"message": "API funcionando correctamente"}
