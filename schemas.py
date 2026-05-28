from pydantic import BaseModel, Field
from typing import Optional

# Esquema base con los campos comunes
class ProductoBase(BaseModel):
    nombre: str = Field(..., max_length=100)
    descripcion: Optional[str] = Field(None, max_length=255)
    precio: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)

# Esquema para recibir datos al crear un producto (no requiere ID)
class ProductoCreate(ProductoBase):
    pass

# Esquema para responder al cliente (incluye el ID generado por la BD)
class ProductoResponse(ProductoBase):
    id: int

    class Config:
        # Permite a Pydantic leer modelos de SQLAlchemy directamente
        from_attributes = True
