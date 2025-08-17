import os

class Config(dict):
  def __init__(self):
    self.update({
      "PORT": int(os.getenv("PORT", "5000")),
      "ALLOWED_ORIGINS": os.getenv("ALLOWED_ORIGINS", "*"),
      "DEFAULT_CURRENCY": os.getenv("DEFAULT_CURRENCY", "USD"),
      "CACHE_TTL_SECONDS": int(os.getenv("CACHE_TTL_SECONDS", "60")),
      "REDIS_URL": os.getenv("REDIS_URL", ""),
      "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO"),
    })
