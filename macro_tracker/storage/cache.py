from __future__ import annotations

import json
import redis


class RedisCache:
    def __init__(self, redis_url: str):
        self.client = redis.from_url(redis_url)

    def get_json(self, key: str):
        raw = self.client.get(key)
        if raw is None:
            return None
        return json.loads(raw)

    def set_json(self, key: str, payload: dict, ttl_seconds: int):
        self.client.setex(key, ttl_seconds, json.dumps(payload))
