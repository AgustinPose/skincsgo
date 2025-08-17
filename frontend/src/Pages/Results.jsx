import React from 'react'
import useSearch from '../hooks/useSearch.js'
import Loader from '../Components/Loader.jsx'
import ErrorBanner from '../Components/ErrorBanner.jsx'
import ResultsTable from '../Components/ResultsTable.jsx'
import { useApp } from '../Context/AppContext.jsx'

export default function Results(){
  const { data, loading, error, q, nextPage, prevPage, page } = useSearch()
  const { currency } = useApp()
  return (
    <div>
      {loading && <Loader />}
      {error && <ErrorBanner message={error} />}
      {!loading && !error && data && (
        <>
          <p className="muted">Resultados para: <strong>{q}</strong> — {data.total} ítems</p>
          <ResultsTable items={data.results} currency={currency} />
          <div className="row" style={{justifyContent:'space-between', marginTop:'.75rem'}}>
            <button className="btn" onClick={prevPage} disabled={page<=1}>◀ Anterior</button>
            <span className="muted">Página {page}</span>
            <button className="btn" onClick={nextPage} disabled={(data.page * data.pageSize) >= data.total}>Siguiente ▶</button>
          </div>
        </>
      )}
    </div>
  )
}
