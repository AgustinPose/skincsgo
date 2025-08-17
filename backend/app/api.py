from flask import Blueprint, request, jsonify, current_app
from .services.search_service import search, ADAPTERS

api_bp = Blueprint('api', __name__)

@api_bp.get('/api/marketplaces')
def marketplaces():
  return jsonify(sorted(list(ADAPTERS.keys())))

@api_bp.get('/api/search')
def search_route():
  q = request.args.get('q', '').strip()
  if len(q) < 2:
    return jsonify({"error": "Parámetro 'q' es obligatorio (mínimo 2 caracteres)."}), 400
  currency = request.args.get('currency', current_app.config.get('DEFAULT_CURRENCY', 'USD'))
  page = int(request.args.get('page', 1))
  limit = int(request.args.get('limit', 20))
  sources = request.args.get('sources', 'skinport')
  sources = [s for s in sources.split(',') if s]
  min_price = request.args.get('min_price')
  max_price = request.args.get('max_price')
  if min_price is not None:
    try: min_price = float(min_price)
    except: min_price = None
  if max_price is not None:
    try: max_price = float(max_price)
    except: max_price = None

  data = search(q=q, currency=currency, page=page, limit=limit, sources=sources, min_price=min_price, max_price=max_price)
  return jsonify(data)
