from sqlalchemy.orm import Session
import models
import schemas

# Obtener todos los productos
def get_productos(db: Session):
    return db.query(models.ProductoModel).all()

# Obtener un producto por ID
def get_producto_by_id(db: Session, producto_id: int):
    return db.query(models.ProductoModel).filter(models.ProductoModel.id == producto_id).first()

# Crear un nuevo producto
def create_producto(db: Session, producto: schemas.ProductoCreate):
    db_producto = models.ProductoModel(
        nombre=producto.nombre,
        descripcion=producto.descripcion,
        precio=producto.precio,
        stock=producto.stock
    )
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)  # Obtiene el ID asignado automáticamente
    return db_producto

# Actualizar un producto existente
def update_producto(db: Session, producto_id: int, producto_actualizado: schemas.ProductoCreate):
    db_producto = get_producto_by_id(db, producto_id)
    if db_producto:
        db_producto.nombre = producto_actualizado.nombre
        db_producto.descripcion = producto_actualizado.descripcion
        db_producto.precio = producto_actualizado.precio
        db_producto.stock = producto_actualizado.stock
        db.commit()
        db.refresh(db_producto)
    return db_producto

# Eliminar un producto
def delete_producto(db: Session, producto_id: int):
    db_producto = get_producto_by_id(db, producto_id)
    if db_producto:
        db.delete(db_producto)
        db.commit()
        return True
    return False
