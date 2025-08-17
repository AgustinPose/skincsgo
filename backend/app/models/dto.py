def normalize_item(marketplace, name, image, price_min, currency='USD', buy_url=None, raw=None):
  return {
    "marketplace": marketplace,
    "name": name,
    "image": image,
    "price_min": float(price_min) if price_min is not None else None,
    "currency": currency,
    "buy_url": buy_url,
    "raw": raw or {},
  }
