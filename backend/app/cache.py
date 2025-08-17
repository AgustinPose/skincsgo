import time, os
try:
  import redis as redis_lib
except Exception:
  redis_lib = None

class TTLCache:
  def __init__(self, ttl_seconds=60, redis_url=None):
    self.ttl = ttl_seconds
    self.store = {}
    self.redis = None
    if redis_url and redis_lib:
      try:
        self.redis = redis_lib.from_url(redis_url)
        self.redis.ping()
      except Exception:
        self.redis = None

  def _now(self): return int(time.time())

  def get(self, key):
    if self.redis:
      val = self.redis.get(f"cache:{key}")
      return None if val is None else val
    # in-memory
    entry = self.store.get(key)
    if not entry: return None
    value, expires = entry
    if self._now() > expires:
      self.store.pop(key, None)
      return None
    return value

  def set(self, key, value):
    expires = self._now() + self.ttl
    if self.redis:
      self.redis.setex(f"cache:{key}", self.ttl, value)
    else:
      self.store[key] = (value, expires)
