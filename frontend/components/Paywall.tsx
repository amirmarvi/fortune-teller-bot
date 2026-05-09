"use client"
import { motion } from "framer-motion"
import { Lock, Star } from "lucide-react"

export function Paywall({ onPay }: { onPay: () => void }) {
  return (
    <motion.div initial={{ opacity: 0, scale: 0.9 }} animate={{ opacity: 1, scale: 1 }} className="bg-white/10 backdrop-blur-xl rounded-3xl p-8 border border-white/20 shadow-2xl text-center">
      <div className="w-20 h-20 bg-yellow-500/20 rounded-full flex items-center justify-center mx-auto mb-6">
        <Lock className="text-yellow-500" size={40} />
      </div>
      <h2 className="text-2xl font-bold mb-4">Your Trial has Expired</h2>
      <p className="text-white/60 mb-8 leading-relaxed">Unlock lifetime access with Telegram Stars.</p>
      <button onClick={onPay} className="w-full bg-yellow-500 hover:bg-yellow-400 text-slate-950 font-bold py-4 px-8 rounded-2xl flex items-center justify-center gap-2 transition-all active:scale-95 shadow-lg shadow-yellow-500/20">
        <Star fill="currentColor" size={20} /> Unlock Premium for 5 Stars
      </button>
    </motion.div>
  )
}
