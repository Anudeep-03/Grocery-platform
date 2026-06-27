import asyncio
import json
import uuid
from datetime import datetime
from .models import OutboundOrderEvent, Invoice
from common.kafka_client import KafkaConsumerClient, KafkaProducerClient

consumer = KafkaConsumerClient(group_id="invoice-group", topics=["outbound.orders"])
producer = KafkaProducerClient()

async def process_invoice(event_data: dict):
    """
    Invoice Service Logic:
    1. Consume event from outbound.orders
    2. Generate Invoice ID
    3. Create Invoice Record
    4. Publish to invoice.orders topic
    """
    try:
        event = OutboundOrderEvent(**event_data)
        print(f"Generating invoice for Order: {event.orderId}")

        # Generate a unique Invoice ID
        invoice_id = f"INV-{uuid.uuid4().hex[:8].upper()}"

        invoice = Invoice(
            invoiceId=invoice_id,
            orderId=event.orderId,
            customerId=event.customerId,
            amount=event.totalAmount,
            date=datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        )

        # Publish the invoice event to Kafka
        producer.publish(
            topic="invoice.orders",
            key=invoice.invoiceId,
            value=invoice.dict()
        )

        print(f"Invoice {invoice_id} generated and published ✅")
        return True
    except Exception as e:
        print(f"Error generating invoice: {e}")
        return False

async def run_worker():
    print("Invoice Worker started... Listening for confirmed orders 🎧")
    while True:
        msg = consumer.consume()
        if msg:
            await process_invoice(msg)
        await asyncio.sleep(0.1)
