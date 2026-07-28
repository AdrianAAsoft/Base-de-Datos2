from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import database
import schemas

# Crea las tablas si no existen al iniciar la aplicación
database.crear_tablas()

app = FastAPI(
    title="API CRUD - Sistema de Inventario",
    description=(
        "API de ejemplo que implementa las 4 operaciones CRUD "
        "(Create, Read, Update, Delete) usando FastAPI. "
        "Caso de uso: gestión de productos de un inventario."
    ),
    version="1.0.0",
)


# ---------------------------------------------------------------------------
# 1. INSERT -> Crear un producto nuevo
# ---------------------------------------------------------------------------
@app.post(
    "/productos",
    response_model=schemas.ProductoResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Productos"],
    summary="Insertar un nuevo producto",
)
def crear_producto(producto: schemas.ProductoCreate, db: Session = Depends(database.get_db)):
    nuevo_producto = database.Producto(**producto.model_dump())
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    return nuevo_producto


# ---------------------------------------------------------------------------
# 2. SELECT -> Consultar todos los productos o uno por id
# ---------------------------------------------------------------------------
@app.get(
    "/productos",
    response_model=List[schemas.ProductoResponse],
    tags=["Productos"],
    summary="Consultar todos los productos",
)
def listar_productos(db: Session = Depends(database.get_db)):
    return db.query(database.Producto).all()


@app.get(
    "/productos/{producto_id}",
    response_model=schemas.ProductoResponse,
    tags=["Productos"],
    summary="Consultar un producto por ID",
)
def obtener_producto(producto_id: int, db: Session = Depends(database.get_db)):
    producto = db.query(database.Producto).filter(database.Producto.id == producto_id).first()
    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto


# ---------------------------------------------------------------------------
# 3. UPDATE -> Editar un producto existente
# ---------------------------------------------------------------------------
@app.put(
    "/productos/{producto_id}",
    response_model=schemas.ProductoResponse,
    tags=["Productos"],
    summary="Editar un producto existente",
)
def actualizar_producto(
    producto_id: int, datos: schemas.ProductoUpdate, db: Session = Depends(database.get_db)
):
    producto = db.query(database.Producto).filter(database.Producto.id == producto_id).first()
    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    datos_actualizados = datos.model_dump(exclude_unset=True)
    for campo, valor in datos_actualizados.items():
        setattr(producto, campo, valor)

    db.commit()
    db.refresh(producto)
    return producto


# ---------------------------------------------------------------------------
# 4. DELETE -> Eliminar un producto
# ---------------------------------------------------------------------------
@app.delete(
    "/productos/{producto_id}",
    tags=["Productos"],
    summary="Eliminar un producto",
)
def eliminar_producto(producto_id: int, db: Session = Depends(database.get_db)):
    producto = db.query(database.Producto).filter(database.Producto.id == producto_id).first()
    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    db.delete(producto)
    db.commit()
    return {"mensaje": f"Producto con id {producto_id} eliminado correctamente"}


@app.get("/", tags=["Estado"])
def raiz():
    return {"mensaje": "API de Inventario funcionando correctamente. Ir a /docs para probarla."}
