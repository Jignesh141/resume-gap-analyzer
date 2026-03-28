import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import { Progress } from '@/components/ui/progress'

const MESSAGES = [
  'Parsing your resume...',
  'Analyzing skills and experience...',
  'Computing semantic matches...',
  'Evaluating job fit...',
  'Generating personalized action plan...',
  'Finalizing analysis...',
]

export function LoadingAnimation() {
  const [messageIndex, setMessageIndex] = useState(0)
  const [progress, setProgress] = useState(0)

  useEffect(() => {
    const messageInterval = setInterval(() => {
      setMessageIndex((prev) => (prev + 1) % MESSAGES.length)
    }, 2000)

    return () => clearInterval(messageInterval)
  }, [])

  useEffect(() => {
    const progressInterval = setInterval(() => {
      setProgress((prev) => Math.min(prev + Math.random() * 20, 90))
    }, 500)

    return () => clearInterval(progressInterval)
  }, [])

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      exit={{ opacity: 0, scale: 0.95 }}
      className="w-full max-w-md mx-auto"
    >
      <div className="space-y-6">
        {/* Animated dots */}
        <div className="flex justify-center gap-2">
          {[0, 1, 2].map((i) => (
            <motion.div
              key={i}
              className="w-3 h-3 rounded-full bg-gradient-to-r from-blue-500 to-purple-500"
              animate={{
                y: [0, -8, 0],
              }}
              transition={{
                duration: 0.6,
                repeat: Infinity,
                delay: i * 0.2,
              }}
            />
          ))}
        </div>

        {/* Message */}
        <motion.div
          key={messageIndex}
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -10 }}
          transition={{ duration: 0.5 }}
          className="text-center"
        >
          <p className="text-sm font-medium text-foreground">
            {MESSAGES[messageIndex]}
          </p>
        </motion.div>

        {/* Progress bar */}
        <Progress value={progress} max={100} animated={true} />

        {/* Percentage */}
        <div className="text-center">
          <p className="text-xs text-muted-foreground">
            {Math.floor(Math.min(progress, 100))}% complete
          </p>
        </div>
      </div>
    </motion.div>
  )
}
