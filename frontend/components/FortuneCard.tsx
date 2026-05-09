"use client"
import { motion } from "framer-motion"
import { Sparkles } from "lucide-react"

export function FortuneCard({ fortune, luckyNumbers }: { fortune: string, luckyNumbers: number[] }) {
  return (
    <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="bg-white/10 backdrop-blur-md rounded-2xl p-6 border border-white/20 shadow-xl">
      <div className="flex items-center gap-2 mb-4 text-yellow-400">
        <Sparkles size={20} />
        <h2 className="text-xl font-bold">Your Daily Fortune</h2>
      </div>
      <p className="text-lg italic mb-6 text-white/90">"{fortune}"</p>
      <div className="space-y-2">
        <p className="text-sm text-white/60 uppercase tracking-wider font-semibold">Lucky Numbers</p>
        <div className="flex gap-2 flex-wrap">
          {luckyNumbers.map((num, i) => (
            <div key={i} className="w-10 h-10 flex items-center justify-center bg-yellow-500/20 border border-yellow-500/50 rounded-full text-yellow-400 font-bold">{num}</div>
          ))}
        </div>
      </div>
    </motion.div>
  )
}
