import httpx
from fastapi import HTTPException, status
from .models import OrderRequest

# User Service URL
USER_SERVICE_URL = "http://localhost:8001"

async def validate_customer(customer_id: str, token: str):
    """
    Calls the User Management Service to verify if the customer exists and is active.
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                f"{USER_SERVICE_URL}/users/{customer_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if response.status_code != 200:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Customer validation failed"
                )
            return response.json()
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"User service unavailable: {str(e)}")

def validate_coupon(coupon_code: str) -> float:
    """
    Mock coupon validation logic.
    Returns the discount amount.
    """
    coupons = {
        "FRESH10": 10.0,
        "SAVE20": 20.0,
        "WELCOME50": 50.0
    }
    return coupons.get(coupon_code, 0.0)
