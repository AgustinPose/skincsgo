import requests
from ..models.dto import normalize_item

API_BASE = "https://api.skinport.com"

class SkinportAdapter:
  name = "skinport"

  def search(self, q: str, currency: str = "USD"):
    # Docs: https://docs.skinport.com/ — public endpoint /v1/items
    # Example: GET https://api.skinport.com/v1/items?app_id=730&currency=USD&tradable=1
    url = f"{API_BASE}/v1/items"
    params = {
      "app_id": 730,
      "currency": currency,
      "tradable": 1
    }
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json() or []

    q_lower = (q or "").lower().strip()
    results = []
    for it in data:
      name = it.get("market_hash_name") or it.get("name") or ""
      if q_lower and q_lower not in name.lower():
        continue
      # Skinport returns min_price and suggested_price in selected currency
      price_min = it.get("min_price") or it.get("min_price_text") or it.get("min") or it.get("price")
      image = it.get("image") or it.get("icon_url")
      url_buy = it.get("url") or it.get("item_page")
      results.append(normalize_item(self.name, name, image, price_min, currency, url_buy, raw=it))
    return results
