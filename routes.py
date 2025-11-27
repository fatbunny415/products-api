from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import List
from sqlalchemy.orm import Session
import database
import models
import schemas

router = APIRouter()

models.Base.metadata.create_all(bind=database.engine)

# ---------------------------
# Seguridad con token simulado
# ---------------------------
security = HTTPBearer()

def verify_admin_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    if credentials.scheme != "Bearer" or credentials.credentials != "admin123":
        raise HTTPException(status_code=403, detail="Token inválido o no autorizado")
    return True

# ---------------------------
# Base de datos
# ---------------------------
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------------------
# Endpoints protegidos
# ---------------------------

# Listar productos (requiere admin)
@router.get("/products", response_model=List[schemas.ProductOut])
def get_products(
    db: Session = Depends(get_db),
    is_admin: bool = Depends(verify_admin_token)
):
    products = db.query(models.Product).all()
    return products

# Listar producto específico (requiere admin)
@router.get("/products/{product_id}", response_model=schemas.ProductOut)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
    is_admin: bool = Depends(verify_admin_token)
):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product

# Crear producto (no requiere admin)
@router.post("/products", response_model=schemas.ProductOut)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = models.Product(
        cod_general=product.cod_general,
        name=product.name,
        description=product.description,
        price=product.price
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# Actualizar producto (no requiere admin)
@router.put("/products/{product_id}", response_model=schemas.ProductOut)
def update_product(product_id: int, product_update: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    db_product.cod_general = product_update.cod_general
    db_product.name = product_update.name
    db_product.description = product_update.description
    db_product.price = product_update.price

    db.commit()
    db.refresh(db_product)
    return db_product

# Eliminar producto (no requiere admin)
@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    db.delete(db_product)
    db.commit()
    return {"message": "Producto eliminado correctamente"}