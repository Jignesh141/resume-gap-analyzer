import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'

interface OverallScoreProps {
  score: number
}

function getScoreColor(score: number): string {
  if (score >= 70) return 'text-green-500'
  if (score >= 40) return 'text-yellow-500'
  return 'text-red-500'
}

function getScoreBgColor(score: number): string {
  if (score >= 70) return 'from-green-500/20 to-emerald-500/20'
  if (score >= 40) return 'from-yellow-500/20 to-orange-500/20'
  return 'from-red-500/20 to-orange-500/20'
}

function getScoreLabel(score: number): string {
  if (score >= 85) return 'Excellent Match'
  if (score >= 70) return 'Strong Match'
  if (score >= 55) return 'Good Match'
  if (score >= 40) return 'Fair Match'
  return 'Needs Improvement'
}

export function OverallScore({ score }: OverallScoreProps) {
  const radius = 70
  const circumference = 2 * Math.PI * radius
  const offset = circumference - (score / 100) * circumference

  return (
    <Card>
      <CardHeader>
        <CardTitle>Overall Match Score</CardTitle>
        <CardDescription>How well your resume matches this job</CardDescription>
      </CardHeader>
      <CardContent className="flex justify-center">
        <motion.div
          className="relative w-48 h-48"
          initial={{ opacity: 0, scale: 0.5 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.6, type: 'spring', stiffness: 100 }}
        >
          <svg width="200" height="200" className="transform -rotate-90">
            {/* Background circle */}
            <circle
              cx="100"
              cy="100"
              r={radius}
              fill="none"
              stroke="currentColor"
              strokeWidth="8"
              className="text-muted"
            />
            {/* Progress circle */}
            <motion.circle
              cx="100"
              cy="100"
              r={radius}
              fill="none"
              stroke="url(#gradient)"
              strokeWidth="8"
              strokeDasharray={circumference}
              strokeDashoffset={circumference}
              animate={{ strokeDashoffset: offset }}
              transition={{ duration: 1.5, ease: 'easeInOut' }}
              strokeLinecap="round"
            />
            <defs>
              <linearGradient id="gradient" x1="0%" y1="0%" x2="100%" y2="100%">
                {score >= 70 ? (
                  <>
                    <stop offset="0%" stopColor="#22c55e" />
                    <stop offset="100%" stopColor="#10b981" />
                  </>
                ) : score >= 40 ? (
                  <>
                    <stop offset="0%" stopColor="#eab308" />
                    <stop offset="100%" stopColor="#f59e0b" />
                  </>
                ) : (
                  <>
                    <stop offset="0%" stopColor="#ef4444" />
                    <stop offset="100%" stopColor="#f97316" />
                  </>
                )}
              </linearGradient>
            </defs>
          </svg>

          {/* Center text */}
          <div className="absolute inset-0 flex flex-col items-center justify-center">
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ delay: 0.5, duration: 0.5 }}
              className="text-center"
            >
              <p className={`text-5xl font-bold ${getScoreColor(score)}`}>
                {Math.round(score)}
              </p>
              <p className="text-xs text-muted-foreground mt-1">out of 100</p>
            </motion.div>
          </div>
        </motion.div>

        {/* Label */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.8, duration: 0.5 }}
          className="absolute bottom-4 left-0 right-0 text-center"
        >
          <p className={`text-sm font-semibold ${getScoreColor(score)}`}>
            {getScoreLabel(score)}
          </p>
        </motion.div>
      </CardContent>
    </Card>
  )
}
