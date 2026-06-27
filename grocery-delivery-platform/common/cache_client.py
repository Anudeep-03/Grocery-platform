import redis
import json
import os

# Redis configuration
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

class CacheClient:
    def __init__(self):
        self.client = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            decode_responses=True
        )

    def get(self, key: str):
        """Retrieve value from cache"""
        try:
            data = self.client.get(key)
            if data:
                return json.loads(data)
            return None
        except Exception as e:
            print(f"Redis GET Error: {e}")
            return None

    def set(self, key: str, value: dict, ttl: int = 3600):
        """Store value in cache with a TTL (default 1 hour)"""
        try:
            self.client.setex(
                key,
                ttl,
                json.dumps(value)
            )
        except Exception as e:
            print(f"Redis SET Error: {e}")

    def delete(self, key: str):
        """Invalidate a cache key"""
        try:
            self.client.delete(key)
        except Exception as e:
            print(f"Redis DELETE Error: {e}")

cache = CacheClient()
