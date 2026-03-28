import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { ArrowRight } from 'lucide-react'
import { SemanticMatch } from '@/types'

interface SemanticMatchesProps {
  semanticMatches: SemanticMatch[]
}

function getScoreColor(score: number): string {
  if (score >= 0.8) return 'text-green-400'
  if (score >= 0.6) return 'text-yellow-400'
  return 'text-blue-400'
}

export function SemanticMatches({ semanticMatches }: SemanticMatchesProps) {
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
    hidden: { opacity: 0, x: -20 },
    show: { opacity: 1, x: 0 },
  }

  if (semanticMatches.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Semantic Matches</CardTitle>
          <CardDescription>
            Terms that are conceptually similar but worded differently
          </CardDescription>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground text-center py-8">
            No semantic matches found. Your terminology aligns well with the job description.
          </p>
        </CardContent>
      </Card>
    )
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Semantic Matches</CardTitle>
        <CardDescription>
          Terms that are conceptually similar but worded differently
        </CardDescription>
      </CardHeader>
      <CardContent>
        <motion.div
          variants={container}
          initial="hidden"
          animate="show"
          className="space-y-3"
        >
          {semanticMatches.map((match, index) => (
            <motion.div
              key={index}
              variants={item}
              className="p-4 rounded-lg bg-muted/50 border border-border hover:border-primary/50 transition-colors"
            >
              <div className="flex items-center justify-between mb-2">
                <div className="flex items-center gap-2 flex-1 min-w-0">
                  <Badge variant="secondary" className="flex-shrink-0">
                    {match.resumeTerm}
                  </Badge>
                  <ArrowRight className="w-4 h-4 text-muted-foreground flex-shrink-0" />
                  <Badge variant="outline" className="flex-shrink-0">
                    {match.jobDescriptionTerm}
                  </Badge>
                </div>
                <div className={`text-sm font-semibold flex-shrink-0 ${getScoreColor(match.similarityScore)}`}>
                  {Math.round(match.similarityScore * 100)}%
                </div>
              </div>
              <p className="text-xs text-muted-foreground">
                {match.explanation}
              </p>
            </motion.div>
          ))}
        </motion.div>
      </CardContent>
    </Card>
  )
}
