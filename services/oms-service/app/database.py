import boto3
import os
from botocore.exceptions import ClientError

# DynamoDB configuration
DYNAMODB_TABLE = "Orders"
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
# If DYNAMODB_ENDPOINT is set, we use local DynamoDB (e.g., http://localhost:8000)
DYNAMODB_ENDPOINT = os.getenv("DYNAMODB_ENDPOINT", None)

class OrderRepository:
    def __init__(self):
        # Initialize the DynamoDB resource
        # If endpoint_url is provided, it connects to Local DynamoDB
        self.dynamodb = boto3.resource(
            'dynamodb',
            region_name=AWS_REGION,
            endpoint_url=DYNAMODB_ENDPOINT
        )
        self.table = self.dynamodb.Table(DYNAMODB_TABLE)
        self._ensure_table_exists()

    def _ensure_table_exists(self):
        """
        Helper to create the table if it doesn't exist.
        Mainly used for local development.
        """
        try:
            self.table.table_status
        except ClientError:
            print(f"Table {DYNAMODB_TABLE} not found. Creating it...")
            self.dynamodb.create_table(
                TableName=DYNAMODB_TABLE,
                KeySchema=[{'AttributeName': 'orderId', 'KeyType': 'HASH'}],
                AttributeDefinitions=[{'AttributeName': 'orderId', 'AttributeType': 'S'}],
                ProvisionedThroughput={'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
            )

    async def save_order(self, order_data):
        """
        Persists the order details to DynamoDB.
        """
        try:
            # In a real async app, we would run this in a thread pool since boto3 is synchronous
            # but for the current setup, we'll keep it simple.
            self.table.put_item(Item=order_data)
            print(f"DYNAMODB SUCCESS: Order {order_data['orderId']} saved.")
            return True
        except ClientError as e:
            print(f"DYNAMODB ERROR: Failed to save order {order_data['orderId']}: {e}")
            return False

    async def get_order(self, order_id: str):
        """
        Retrieves an order by its ID.
        """
        try:
            response = self.table.get_item(Key={'orderId': order_id})
            return response.get('Item')
        except ClientError as e:
            print(f"DYNAMODB ERROR: Failed to retrieve order {order_id}: {e}")
            return None

db = OrderRepository()
