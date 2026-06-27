from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class OrderItem(BaseModel):
    productId: str
    productName: str
    quantity: int
    price: float

class OrderRequest(BaseModel):
    customerId: str
    items: List[OrderItem]
    couponCode: Optional[str] = None
    discount: float = 0.0
    totalAmount: float

class OrderResponse(BaseModel):
    orderId: str
    customerId: str
    status: str = "PENDING"
    totalAmount: float
    createdAt: datetime
