import React from 'react'
import { Routes, Route, Link } from 'react-router-dom'
import { AppProvider } from './Context/AppContext.jsx'
import Home from './Pages/Home.jsx'
import Results from './Pages/Results.jsx'
import './App.css'

export default function App() {
  return (
    <AppProvider>
      <header>
        <div className="container">
          <Link to="/" className="title">Comparador de Skins CS2</Link>
          <a href="https://docs.skinport.com/" target="_blank" rel="noreferrer" className="muted">Fuente: Skinport API</a>
        </div>
      </header>
      <main className="container" style={{paddingTop:'1rem'}}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/results" element={<Results />} />
        </Routes>
      </main>
    </AppProvider>
  )
}
