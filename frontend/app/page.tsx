"use client"
import { useEffect, useState } from "react"
import { useTelegram } from "@/context/TelegramContext"
import { FortuneCard } from "@/components/FortuneCard"
import { QuoteDisplay } from "@/components/QuoteDisplay"
import { Paywall } from "@/components/Paywall"
import axios from "axios"
import { Loader2 } from "lucide-react"

export default function Home() {
  const { user, isReady } = useTelegram()
  const [data, setData] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [needsPayment, setNeedsPayment] = useState(false)
  const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api'

  useEffect(() => {
    if (isReady && user) fetchFortune()
  }, [isReady, user])

  const fetchFortune = async () => {
    try {
      setLoading(true)
      const res = await axios.get(`${API_URL}/fortunes/?telegram_id=${user.id}`)
      setData(res.data)
      setNeedsPayment(false)
    } catch (err: any) {
      if (err.response?.status === 403 && err.response?.data?.needs_payment) setNeedsPayment(true)
      else setError("Failed to load your fortune.")
    } finally {
      setLoading(false)
    }
  }

  if (!isReady || loading) return <div className="flex flex-col items-center justify-center min-h-[80vh] gap-4"><Loader2 className="animate-spin text-yellow-500" size={48} /><p>Reading the stars...</p></div>
  return (
    <main className="max-w-md mx-auto p-6 space-y-8">
      <header className="text-center py-4"><h1 className="text-3xl font-extrabold bg-gradient-to-r from-yellow-200 via-yellow-400 to-yellow-600 bg-clip-text text-transparent">Fortune Cookie</h1><p className="text-white/40 text-sm">Hello, {user?.first_name || 'Seeker'}</p></header>
      {needsPayment ? <Paywall onPay={() => alert("Use /premium in the bot!")} /> : error ? <div className="bg-red-500/20 p-4 rounded-xl text-center">{error}</div> : data ? <div className="space-y-8"><FortuneCard fortune={data.fortune} luckyNumbers={data.lucky_numbers} /><QuoteDisplay text={data.quote} author={data.author} /></div> : null}
    </main>
  )
}
