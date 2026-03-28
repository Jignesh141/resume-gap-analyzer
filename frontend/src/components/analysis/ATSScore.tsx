import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { AlertCircle, CheckCircle2, TrendingUp } from 'lucide-react'
import { ATSMetrics } from '@/types'

interface ATSScoreProps {
  atsMetrics: ATSMetrics
}

function getMetricColor(score: number): string {
  if (score >= 80) return 'text-green-500'
  if (score >= 60) return 'text-yellow-500'
  return 'text-red-500'
}

function getMetricBg(score: number): string {
  if (score >= 80) return 'bg-green-500/10'
  if (score >= 60) return 'bg-yellow-500/10'
  return 'bg-red-500/10'
}

export function ATSScore({ atsMetrics }: ATSScoreProps) {
  const metrics = [
    {
      label: 'Keyword Optimization',
      score: atsMetrics.keywordOptimization,
    },
    {
      label: 'Formatting',
      score: atsMetrics.formatting,
    },
    {
      label: 'Structure',
      score: atsMetrics.structureScore,
    },
  ]

  const container = {
    hidden: { opacity: 0 },
    show: {
      opacity: 1,
      transition: {
        staggerChildren: 0.1,
      },
    },
  }

  const item = {
    hidden: { opacity: 0, y: 10 },
    show: { opacity: 1, y: 0 },
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>ATS Compatibility Score</CardTitle>
        <CardDescription>
          How well your resume is optimized for Applicant Tracking Systems
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Overall Score */}
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          className={`p-6 rounded-lg border-2 ${getMetricBg(atsMetrics.overallScore)}`}
        >
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-muted-foreground mb-1">Overall ATS Score</p>
              <p className={`text-4xl font-bold ${getMetricColor(atsMetrics.overallScore)}`}>
                {Math.round(atsMetrics.overallScore)}
              </p>
            </div>
            <TrendingUp
              className={`w-12 h-12 ${getMetricColor(atsMetrics.overallScore)} opacity-50`}
            />
          </div>
        </motion.div>

        {/* Metrics Grid */}
        <motion.div
          variants={container}
          initial="hidden"
          animate="show"
          className="grid grid-cols-3 gap-3"
        >
          {metrics.map((metric) => (
            <motion.div
              key={metric.label}
              variants={item}
              className={`p-4 rounded-lg border ${getMetricBg(metric.score)}`}
            >
              <p className="text-xs text-muted-foreground mb-2">{metric.label}</p>
              <div className="flex items-center justify-between">
                <p className={`text-2xl font-bold ${getMetricColor(metric.score)}`}>
                  {Math.round(metric.score)}
                </p>
                <div className="w-12 h-12 rounded-full border-4 border-muted flex items-center justify-center">
                  <div
                    className={`w-10 h-10 rounded-full flex items-center justify-center ${getMetricBg(metric.score)}`}
                    style={{
                      background: `conic-gradient(
                        ${getMetricColor(metric.score)} ${metric.score * 3.6}deg,
                        rgba(255,255,255,0.1) 0deg
                      )`,
                    }}
                  />
                </div>
              </div>
            </motion.div>
          ))}
        </motion.div>

        {/* Issues */}
        {atsMetrics.issues.length > 0 && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="space-y-2"
          >
            <div className="flex items-center gap-2 mb-3">
              <AlertCircle className="w-4 h-4 text-red-500" />
              <p className="font-semibold text-sm text-red-400">Issues Found</p>
            </div>
            <div className="space-y-2">
              {atsMetrics.issues.map((issue, index) => (
                <motion.div
                  key={index}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.3 + index * 0.05 }}
                  className="flex gap-2 text-xs text-muted-foreground bg-red-500/10 border border-red-500/20 rounded p-2"
                >
                  <span className="flex-shrink-0">•</span>
                  <span>{issue}</span>
                </motion.div>
              ))}
            </div>
          </motion.div>
        )}

        {/* Recommendations */}
        {atsMetrics.recommendations.length > 0 && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
            className="space-y-2"
          >
            <div className="flex items-center gap-2 mb-3">
              <CheckCircle2 className="w-4 h-4 text-green-500" />
              <p className="font-semibold text-sm text-green-400">Recommendations</p>
            </div>
            <div className="space-y-2">
              {atsMetrics.recommendations.map((rec, index) => (
                <motion.div
                  key={index}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.4 + index * 0.05 }}
                  className="flex gap-2 text-xs text-muted-foreground bg-green-500/10 border border-green-500/20 rounded p-2"
                >
                  <span className="flex-shrink-0">✓</span>
                  <span>{rec}</span>
                </motion.div>
              ))}
            </div>
          </motion.div>
        )}
      </CardContent>
    </Card>
  )
}
