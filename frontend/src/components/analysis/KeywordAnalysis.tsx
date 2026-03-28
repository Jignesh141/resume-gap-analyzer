import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { AlertCircle } from 'lucide-react'
import { KeywordMatch } from '@/types'

interface KeywordAnalysisProps {
  matchedKeywords: string[]
  missingKeywords: string[]
  weakKeywords: string[]
  keywordMatches: KeywordMatch[]
}

export function KeywordAnalysis({
  matchedKeywords,
  missingKeywords,
  weakKeywords,
  keywordMatches,
}: KeywordAnalysisProps) {
  const highPriorityMissing = keywordMatches
    .filter((k) => !k.matched && k.priority === 'HIGH')
    .slice(0, 5)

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
    <div className="space-y-4">
      {/* High Priority Missing Keywords Alert */}
      {highPriorityMissing.length > 0 && (
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          className="bg-red-500/10 border border-red-500/30 rounded-lg p-4"
        >
          <div className="flex gap-3">
            <AlertCircle className="w-5 h-5 text-red-500 flex-shrink-0 mt-0.5" />
            <div className="flex-1 min-w-0">
              <p className="font-semibold text-sm text-red-400 mb-2">
                Critical Keywords Missing
              </p>
              <div className="flex flex-wrap gap-2">
                {highPriorityMissing.map((kw) => (
                  <Badge
                    key={kw.keyword}
                    variant="destructive"
                    className="bg-red-500/30 text-red-300 border-red-500/50"
                  >
                    {kw.keyword}
                  </Badge>
                ))}
              </div>
              <p className="text-xs text-red-400/80 mt-2">
                These keywords appear critical for ATS screening. Consider adding them to your
                resume.
              </p>
            </div>
          </div>
        </motion.div>
      )}

      {/* Matched Keywords */}
      <Card>
        <CardHeader>
          <CardTitle className="text-lg">Matched Keywords</CardTitle>
          <CardDescription>Keywords in your resume matching the job</CardDescription>
        </CardHeader>
        <CardContent>
          <motion.div
            variants={container}
            initial="hidden"
            animate="show"
            className="flex flex-wrap gap-2"
          >
            {matchedKeywords.length > 0 ? (
              matchedKeywords.slice(0, 20).map((keyword) => (
                <motion.div key={keyword} variants={item}>
                  <Badge
                    variant="success"
                    className="bg-green-500/20 text-green-400 border-green-500/30"
                  >
                    ✓ {keyword}
                  </Badge>
                </motion.div>
              ))
            ) : (
              <p className="text-sm text-muted-foreground">
                No specific matched keywords found
              </p>
            )}
          </motion.div>
          {matchedKeywords.length > 20 && (
            <p className="text-xs text-muted-foreground mt-3">
              +{matchedKeywords.length - 20} more matched keywords
            </p>
          )}
        </CardContent>
      </Card>

      {/* Missing Keywords */}
      <Card>
        <CardHeader>
          <CardTitle className="text-lg">Missing Keywords</CardTitle>
          <CardDescription>Keywords not found in your resume</CardDescription>
        </CardHeader>
        <CardContent>
          <motion.div
            variants={container}
            initial="hidden"
            animate="show"
            className="flex flex-wrap gap-2"
          >
            {missingKeywords.length > 0 ? (
              missingKeywords.slice(0, 20).map((keyword) => (
                <motion.div key={keyword} variants={item}>
                  <Badge
                    variant="destructive"
                    className="bg-red-500/20 text-red-400 border-red-500/30"
                  >
                    ✗ {keyword}
                  </Badge>
                </motion.div>
              ))
            ) : (
              <p className="text-sm text-muted-foreground">
                All critical keywords are present!
              </p>
            )}
          </motion.div>
          {missingKeywords.length > 20 && (
            <p className="text-xs text-muted-foreground mt-3">
              +{missingKeywords.length - 20} more missing keywords
            </p>
          )}
        </CardContent>
      </Card>

      {/* Weak Keywords */}
      {weakKeywords.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">Weak Matches</CardTitle>
            <CardDescription>Keywords that could use more emphasis</CardDescription>
          </CardHeader>
          <CardContent>
            <motion.div
              variants={container}
              initial="hidden"
              animate="show"
              className="flex flex-wrap gap-2"
            >
              {weakKeywords.slice(0, 20).map((keyword) => (
                <motion.div key={keyword} variants={item}>
                  <Badge
                    variant="warning"
                    className="bg-yellow-500/20 text-yellow-400 border-yellow-500/30"
                  >
                    ~ {keyword}
                  </Badge>
                </motion.div>
              ))}
            </motion.div>
            {weakKeywords.length > 20 && (
              <p className="text-xs text-muted-foreground mt-3">
                +{weakKeywords.length - 20} more weak matches
              </p>
            )}
          </CardContent>
        </Card>
      )}
    </div>
  )
}
