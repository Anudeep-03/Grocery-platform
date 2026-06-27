from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class OutboundOrderEvent(BaseModel):
    orderId: str
    customerId: str
    status: str
    totalAmount: float

class Invoice(BaseModel):
    invoiceId: str
    orderId: str
    customerId: str
    amount: float
    date: str
    status: str = "PAID"
