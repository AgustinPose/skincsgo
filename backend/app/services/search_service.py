import json, hashlib
from flask import current_app
from ..cache import TTLCache
from ..adapters.skinport_adapter import SkinportAdapter

# registry (easy to extender)
ADAPTERS = {
  "skinport": SkinportAdapter(),
}

cache = None

def _get_cache():
  global cache
  if cache is None:
    ttl = current_app.config.get("CACHE_TTL_SECONDS", 60)
    redis_url = current_app.config.get("REDIS_URL")
    cache = TTLCache(ttl_seconds=ttl, redis_url=redis_url)
  return cache

def _cache_key(params: dict):
  key = json.dumps(params, sort_keys=True)
  return hashlib.sha256(key.encode()).hexdigest()

def search_all(q, currency="USD", sources=None):
  sources = sources or ["skinport"]
  results = []
  for src in sources:
    adapter = ADAPTERS.get(src)
    if not adapter: 
      continue
    try:
      results.extend(adapter.search(q=q, currency=currency))
    except Exception as e:
      current_app.logger.warning("Adapter %s failed: %s", src, e)
  return results

def search(q, currency="USD", page=1, limit=20, sources=None, min_price=None, max_price=None):
  params = {"q":q, "currency":currency, "page":page, "limit":limit, "sources":sources, "min_price":min_price, "max_price":max_price}
  key = _cache_key(params)
  c = _get_cache()
  cached = c.get(key)
  if cached:
    return json.loads(cached)

  all_items = search_all(q=q, currency=currency, sources=sources)
  # optional filters
  if min_price is not None:
    all_items = [x for x in all_items if x.get("price_min") is not None and float(x["price_min"]) >= float(min_price)]
  if max_price is not None:
    all_items = [x for x in all_items if x.get("price_min") is not None and float(x["price_min"]) <= float(max_price)]

  total = len(all_items)
  start = max(0, (page-1) * limit)
  end = start + limit
  paged = all_items[start:end]

  out = {
    "results": paged,
    "page": page,
    "pageSize": limit,
    "total": total,
  }
  c.set(key, json.dumps(out))
  return out
