import React, { createContext, useContext, useState } from 'react'

const Ctx = createContext(null)
export const useApp = () => useContext(Ctx)

export function AppProvider({ children }) {
  const [currency, setCurrency] = useState('USD')
  const [sources, setSources] = useState(['skinport'])
  return (
    <Ctx.Provider value={{ currency, setCurrency, sources, setSources }}>
      {children}
    </Ctx.Provider>
  )
}
