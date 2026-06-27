from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class OrderItem(BaseModel):
    productId: str
    productName: str
    quantity: int
    price: float

class OMSOrderEvent(BaseModel):
    orderId: str
    customerId: str
    items: List[OrderItem]
    coupon: Optional[str]
    totalAmount: float
    timestamp: str

class OrderStatus(BaseModel):
    orderId: str
    status: str
    processedAt: datetime
