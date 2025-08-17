const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000'

export async function searchSkins({ q, currency='USD', limit=20, page=1, sources=['skinport'], minPrice, maxPrice }) {
  const params = new URLSearchParams({ q, currency, limit, page })
  if (sources?.length) params.set('sources', sources.join(','))
  if (minPrice != null) params.set('min_price', String(minPrice))
  if (maxPrice != null) params.set('max_price', String(maxPrice))
  const res = await fetch(`${BASE_URL}/api/search?${params.toString()}`)
  if (!res.ok) throw new Error(`Error ${res.status}`)
  return res.json()
}

export async function getMarketplaces() {
  const res = await fetch(`${BASE_URL}/api/marketplaces`)
  if (!res.ok) throw new Error('No se pudieron cargar los marketplaces')
  return res.json()
}
