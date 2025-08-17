export default function PriceTag({ amount, currency }) {
  const value = Number(amount).toLocaleString('es-UY', { style: 'currency', currency })
  return <span className="pill">{value}</span>
}
