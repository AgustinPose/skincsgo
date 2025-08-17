import PriceTag from './PriceTag.jsx'

export default function ResultsTable({ items = [], currency }){
  if (!items.length) return <div className="card muted">No se encontraron resultados.</div>
  return (
    <div className="card">
      <table>
        <thead>
          <tr>
            <th>Imagen</th>
            <th>Nombre</th>
            <th>Marketplace</th>
            <th>Precio mínimo</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {items.map((it, idx) => (
            <tr key={idx}>
              <td><img className="thumb" src={it.image} alt={it.name} /></td>
              <td>{it.name}</td>
              <td>{it.marketplace}</td>
              <td><PriceTag amount={it.price_min} currency={currency} /></td>
              <td>{it.buy_url ? <a className="btn" href={it.buy_url} target="_blank" rel="noreferrer">Ver/Comprar</a> : null}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
