"use client"
import { Quote } from "lucide-react"

export function QuoteDisplay({ text, author }: { text: string, author: string }) {
  return (
    <div className="relative p-6 rounded-2xl bg-indigo-500/10 border border-indigo-500/20 italic">
      <Quote className="absolute -top-3 -left-3 text-indigo-400 opacity-50" size={32} />
      <p className="text-white/80 mb-2 leading-relaxed">{text}</p>
      <p className="text-right text-indigo-300 font-medium">— {author}</p>
    </div>
  )
}
