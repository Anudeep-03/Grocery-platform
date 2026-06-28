import asyncio
import json
import httpx
from .models import OMSOrderEvent
from common.kafka_client import KafkaConsumerClient, KafkaProducerClient
from .database import db

# Service URLs
INVENTORY_SERVICE_URL = "http://localhost:8002"

consumer = KafkaConsumerClient(group_id="oms-group", topics=["admin.orders"])
producer = KafkaProducerClient()

async def process_order(event_data: dict):
    """
    OMS Logic:
    1. Consume order event
    2. Call Inventory Service to reserve inventory
    3. If available: Update Order status and save to DB
    4. Publish successful order event to outbound.orders
    """
    try:
        event = OMSOrderEvent(**event_data)
        print(f"Processing Order: {event.orderId}")

        # 1. Reserve Inventory for each item
        async with httpx.AsyncClient() as client:
            for item in event.items:
                # Call Inventory Service /inventory/reserve
                resp = await client.post(
                    f"{INVENTORY_SERVICE_URL}/inventory/reserve",
                    params={"productId": item.productId, "quantity": item.quantity}
                )
                if resp.status_code != 200:
                    print(f"Inventory failure for product {item.productId}: {resp.text}")
                    # In a real app, we would trigger a 'Compensating Transaction' (Saga Pattern)
                    # to release already reserved items for this order.
                    return False

        # 2. Save to DynamoDB
        await db.save_order({
            "orderId": event.orderId,
            "customerId": event.customerId,
            "amount": event.totalAmount,
            "status": "CONFIRMED",
            "items": [i.dict() for i in event.items]
        })

        # 3. Publish to outbound.orders
        success_event = {
            "orderId": event.orderId,
            "customerId": event.customerId,
            "status": "CONFIRMED",
            "totalAmount": event.totalAmount
        }
        producer.publish(topic="outbound.orders", key=event.orderId, value=success_event)

        print(f"Order {event.orderId} processed successfully ✅")
        return True

    except Exception as e:
        print(f"Error processing order: {e}")
        return False

async def run_worker():
    print("OMS Worker started... Listening for orders 🎧")
    while True:
        msg = consumer.consume()
        if msg:
            await process_order(msg)
        await asyncio.sleep(0.1) # Prevent CPU spiking
