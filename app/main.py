from fastapi import FastAPI

app = FastAPI(title="Sistema de Gestión de Servicios")

@app.get("/")
def read_root():
    return {"message": "API funcionando correctamente"}
