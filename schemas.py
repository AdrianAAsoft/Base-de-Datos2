from pydantic import BaseModel, Field
from typing import Optional


class ProductoBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100, example="Laptop HP")
    descripcion: Optional[str] = Field(None, max_length=255, example="Laptop 15 pulgadas, 8GB RAM")
    precio: float = Field(..., gt=0, example=549.99)
    stock: int = Field(..., ge=0, example=10)


class ProductoCreate(ProductoBase):
    """Esquema usado para el INSERT (POST)."""
    pass


class ProductoUpdate(BaseModel):
    """Esquema usado para el UPDATE (PUT). Todos los campos son opcionales
    para permitir actualizaciones parciales si se desea."""
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    descripcion: Optional[str] = Field(None, max_length=255)
    precio: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)


class ProductoResponse(ProductoBase):
    """Esquema usado para el SELECT (respuesta al cliente)."""
    id: int

    class Config:
        from_attributes = True  # permite convertir el modelo SQLAlchemy a JSON
