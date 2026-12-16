import os
import time
from .config import REDIS_URL

class URLCache:
    """Redis cache with an in-process TTL fallback for local tests/development."""
    def __init__(self, ttl_seconds: int = 300):
        self.ttl = ttl_seconds
        self.local: dict[str, tuple[str, float]] = {}
        self.client = None
        try:
            import redis
            client = redis.Redis.from_url(REDIS_URL, decode_responses=True, socket_connect_timeout=0.2)
            client.ping()
            self.client = client
        except Exception:
            self.client = None

    def get(self, code: str) -> str | None:
        if self.client:
            try:
                return self.client.get(f"url:{code}")
            except Exception:
                pass
        item = self.local.get(code)
        if not item:
            return None
        value, expires = item
        if expires < time.monotonic():
            self.local.pop(code, None)
            return None
        return value

    def set(self, code: str, url: str) -> None:
        if self.client:
            try:
                self.client.setex(f"url:{code}", self.ttl, url)
                return
            except Exception:
                pass
        self.local[code] = (url, time.monotonic() + self.ttl)

    def delete(self, code: str) -> None:
        self.local.pop(code, None)
        if self.client:
            try:
                self.client.delete(f"url:{code}")
            except Exception:
                pass

cache = URLCache()
