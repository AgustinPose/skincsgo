import React, { useState } from 'react'
import { useApp } from '../Context/AppContext.jsx'
import { useNavigate } from 'react-router-dom'

export default function SearchBar() {
  const [query, setQuery] = useState('')
  const { currency, setCurrency } = useApp()
  const navigate = useNavigate()

  const go = (e) => {
    e.preventDefault()
    if (query.trim().length < 2) return
    navigate(`/results?q=${encodeURIComponent(query.trim())}`)
  }

  return (
    <form onSubmit={go} className="card" style={{display:'flex', gap:'.75rem', alignItems:'center'}}>
      <input className="input" placeholder="Buscar skin (ej: AK-47 Redline)" value={query} onChange={e => setQuery(e.target.value)} />
      <select className="input" style={{maxWidth:'140px'}} value={currency} onChange={e => setCurrency(e.target.value)}>
        <option value="USD">USD</option>
        <option value="EUR">EUR</option>
        <option value="UYU">UYU</option>
      </select>
      <button className="btn" type="submit">Buscar</button>
    </form>
  )
}
