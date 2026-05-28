from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List
import os

import models
import schemas
import crud
from database import engine, get_db

# Crear las tablas en la Base de Datos al iniciar
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI RDS Workshop",
    description="API CRUD conectada a Amazon RDS MySQL ejecutándose en un contenedor Docker"
)

# Servir la interfaz visual del Dashboard
@app.get("/dashboard", response_class=HTMLResponse, tags=["Dashboard"])
def read_dashboard():
    html_path = os.path.join(os.path.dirname(__file__), "dashboard.html")
    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read(), status_code=200)
    return HTMLResponse(content="<h1>Dashboard no encontrado</h1>", status_code=404)

# Raíz de cortesía
@app.get("/", tags=["Root"])
def read_root():
    return {"message": "¡API de FastAPI funcionando correctamente!"}


# CREAR (POST)
@app.post("/productos", response_model=schemas.ProductoResponse, status_code=status.HTTP_201_CREATED, tags=["Productos"])
def crear_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    return crud.create_producto(db=db, producto=producto)

# LEER TODOS (GET)
@app.get("/productos", response_model=List[schemas.ProductoResponse], tags=["Productos"])
def listar_productos(db: Session = Depends(get_db)):
    return crud.get_productos(db=db)

# LEER UNO (GET por ID)
@app.get("/productos/{producto_id}", response_model=schemas.ProductoResponse, tags=["Productos"])
def obtener_producto(producto_id: int, db: Session = Depends(get_db)):
    db_producto = crud.get_producto_by_id(db=db, producto_id=producto_id)
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

# ACTUALIZAR (PUT)
@app.put("/productos/{producto_id}", response_model=schemas.ProductoResponse, tags=["Productos"])
def actualizar_producto(producto_id: int, producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    db_producto = crud.update_producto(db=db, producto_id=producto_id, producto_actualizado=producto)
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

# ELIMINAR (DELETE)
@app.delete("/productos/{producto_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Productos"])
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    exito = crud.delete_producto(db=db, producto_id=producto_id)
    if not exito:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return
