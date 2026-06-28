from pydantic import BaseModel, Field
from typing import Optional

class Product(BaseModel):
    productId: str
    productName: str
    category: str
    price: float
    quantityAvailable: int
    warehouseId: str

class ProductCreate(BaseModel):
    productName: str
    category: str
    price: float
    quantityAvailable: int
    warehouseId: str

class ProductUpdate(BaseModel):
    productName: Optional[str] = None
    price: Optional[float] = None
    quantityAvailable: Optional[int] = None
