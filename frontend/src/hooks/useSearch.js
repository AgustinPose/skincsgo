import { useEffect, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { searchSkins } from '../Services/api.js'
import { useApp } from '../Context/AppContext.jsx'

export default function useSearch() {
  const [params, setParams] = useSearchParams()
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [data, setData] = useState(null)
  const { currency } = useApp()

  const q = params.get('q') || ''
  const page = Number(params.get('page') || 1)

  useEffect(() => {
    if (!q || q.length < 2) return
    setLoading(true); setError(null)
    searchSkins({ q, currency, page }).then(setData).catch((e) => setError(e.message)).finally(() => setLoading(false))
  }, [q, currency, page])

  const setQuery = (next) => {
    const np = new URLSearchParams(params)
    np.set('q', next)
    np.set('page', '1')
    setParams(np)
  }
  const nextPage = () => setParams(prev => {
    const np = new URLSearchParams(prev); np.set('page', String(page + 1)); return np
  })
  const prevPage = () => setParams(prev => {
    const np = new URLSearchParams(prev); np.set('page', String(Math.max(1, page - 1))); return np
  })

  return { q, setQuery, page, nextPage, prevPage, loading, error, data }
}
