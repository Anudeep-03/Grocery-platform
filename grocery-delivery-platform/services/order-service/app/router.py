from fastapi import APIRouter, Depends, HTTPException, status, Header
from .models import OrderRequest, OrderResponse
from .services import validate_customer, validate_coupon
from datetime import datetime
import uuid
import json
from common.kafka_client import KafkaProducerClient

router = APIRouter()
producer = KafkaProducerClient()

@router.post("/orders/place", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def place_order(order_req: OrderRequest, authorization: str = Header(None)):
    # 1. Validate Authentication Token
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")

    token = authorization.replace("Bearer ", "")

    # 2. Validate Customer using User-Service
    await validate_customer(order_req.customerId, token)

    # 3. Validate Coupon
    discount = 0.0
    if order_req.couponCode:
        discount = validate_coupon(order_req.couponCode)

    final_amount = max(0, order_req.totalAmount - discount)

    # 4. Generate Order ID
    order_id = str(uuid.uuid4())

    # 5. Publish order event to Kafka (THE CORE OF PHASE 6)
    event_payload = {
        "orderId": order_id,
        "customerId": order_req.customerId,
        "items": [item.dict() for item in order_req.items],
        "coupon": order_req.couponCode,
        "totalAmount": final_amount,
        "timestamp": datetime.utcnow().isoformat()
    }

    producer.publish(
        topic="admin.orders",
        key=order_id,
        value=event_payload
    )

    return OrderResponse(
        orderId=order_id,
        customerId=order_req.customerId,
        totalAmount=final_amount,
        createdAt=datetime.utcnow()
    )
