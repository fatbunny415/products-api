from pydantic import BaseModel

class ProductCreate(BaseModel):
    cod_general: str
    name: str
    description: str
    price: float

class ProductOut(ProductCreate):
    id: int
    class Config:
        orm_mode = True