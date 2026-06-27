from fastapi import APIRouter, Depends, HTTPException, status, Header
from .models import OrderRequest, OrderResponse
from .services import validate_customer, validate_coupon
from datetime import datetime
import uuid

router = APIRouter()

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

    # Note: In Phase 6, we will implement the Kafka Producer here to publish the order event.
    # For now, we simulate the hand-off.
    print(f"SIMULATING KAFKA PUBLISH: Order {order_id} for customer {order_req.customerId}")

    return OrderResponse(
        orderId=order_id,
        customerId=order_req.customerId,
        totalAmount=final_amount,
        createdAt=datetime.utcnow()
    )
