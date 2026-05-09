"use client"
import { createContext, useContext, useEffect, useState } from "react"

interface TelegramContextType {
  user: any
  isReady: boolean
}

const TelegramContext = createContext<TelegramContextType | null>(null)

export function TelegramProvider({ children }: { children: React.ReactNode }) {
  const [isReady, setIsReady] = useState(false)
  const [user, setUser] = useState<any>(null)

  useEffect(() => {
    if (typeof window !== 'undefined' && (window as any).Telegram?.WebApp) {
      const tg = (window as any).Telegram.WebApp
      tg.ready()
      tg.expand()
      if (tg.initDataUnsafe?.user) setUser(tg.initDataUnsafe.user)
      setIsReady(true)
    } else {
      setUser({ id: 999, first_name: 'Test', username: 'testuser' })
      setIsReady(true)
    }
  }, [])

  return (
    <TelegramContext.Provider value={{ user, isReady }}>
      {children}
    </TelegramContext.Provider>
  )
}

export const useTelegram = () => {
  const context = useContext(TelegramContext)
  if (!context) throw new Error("useTelegram must be used within TelegramProvider")
  return context
}
