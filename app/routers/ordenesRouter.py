from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.dependencies import getDb, ObtenerUsuarioActual, requiereAdmin
from app.models import Orden
from app.schemas.ordenSchemas import OrdenCreate, OrdenRead

router = APIRouter(prefix="/ordenes", tags=["Ordenes"])

@router.get("/obtenerOrden", dependencies=[Depends(requiereAdmin)])
def obtenerOrden(db: Session = Depends(getDb), user = Depends(ObtenerUsuarioActual)):
    if user.rol == "cliente":
        ordenes = db.query(Orden).filter(Orden.clienteId == user.cliente.id).all()
    elif user.rol == "empleado":
        ordenes = db.query(Orden).filter(Orden.empleadoId == user.empleado.id).all()
    else:
        ordenes = db.query(Orden).all()
    
    return {"Ordenes": ordenes}

