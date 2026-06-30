from confluent_kafka import Producer, Consumer
import os
import json
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Kafka configuration
KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")

class KafkaProducerClient:
    def __init__(self):
        self.producer = Producer({
            'bootstrap.servers': KAFKA_BOOTSTRAP_SERVERS,
            'client.id': 'grocery-platform-producer'
        })

    def _delivery_report(self, err, msg):
        """ Called once for each message produced to indicate delivery result.
            The topic, partition and offset are contained in the 'msg' object.
        """
        if err is not None:
            logger.error(f"Message delivery failed: {err}")
        else:
            logger.info(f"Message delivered to {msg.topic()} [{msg.partition()}]")

    def send_message(self, topic: str, key: str, value: dict):
        """Send a message to a Kafka topic"""
        try:
            payload = json.dumps(value).encode('utf-8')
            self.producer.produce(
                topic,
                key=key,
                value=payload,
                callback=self._delivery_report
            )
            # Poll for delivery reports
            self.producer.poll(0)
        except Exception as e:
            logger.error(f"Kafka produce error: {e}")

    def flush(self):
        """Ensure all pending messages are delivered"""
        self.producer.flush()

class KafkaConsumerClient:
    def __init__(self, group_id: str):
        self.consumer = Consumer({
            'bootstrap.servers': KAFKA_BOOTSTRAP_SERVERS,
            'group.id': group_id,
            'auto.offset.reset': 'earliest'
        })

    def subscribe(self, topics: list):
        self.consumer.subscribe(topics)

    def poll(self, timeout=1.0):
        msg = self.consumer.poll(timeout)
        if msg is None:
            return None
        if msg.error():
            logger.error(f"Consumer error: {msg.error()}")
            return None
        return msg.value().decode('utf-8')

    def close(self):
        self.consumer.close()

# Global instance
kafka_producer = KafkaProducerClient()
