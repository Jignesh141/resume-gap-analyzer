import { motion } from 'framer-motion'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { OverallScore } from './OverallScore'
import { SkillGapChart } from './SkillGapChart'
import { KeywordAnalysis } from './KeywordAnalysis'
import { SemanticMatches } from './SemanticMatches'
import { ActionPlan } from './ActionPlan'
import { ATSScore } from './ATSScore'
import { AnalysisResponse } from '@/types'
import {
  BarChart3,
  Zap,
  Target,
  Hash,
  AlertCircle,
  CheckCircle,
} from 'lucide-react'

interface AnalysisResultsProps {
  data: AnalysisResponse
}

export function AnalysisResults({ data }: AnalysisResultsProps) {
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
    hidden: { opacity: 0, y: 20 },
    show: { opacity: 1, y: 0 },
  }

  return (
    <motion.div
      variants={container}
      initial="hidden"
      animate="show"
      className="space-y-6"
    >
      {/* Hero Section */}
      <motion.div variants={item}>
        <OverallScore score={data.overallMatchScore} />
      </motion.div>

      {/* Tabs Section */}
      <motion.div variants={item}>
        <Tabs defaultValue="skills" className="w-full">
          <TabsList className="grid w-full grid-cols-2 lg:grid-cols-5 h-auto p-1 bg-muted">
            <TabsTrigger value="skills" className="gap-2 text-xs">
              <BarChart3 className="w-4 h-4" />
              <span className="hidden sm:inline">Skills</span>
            </TabsTrigger>
            <TabsTrigger value="keywords" className="gap-2 text-xs">
              <Hash className="w-4 h-4" />
              <span className="hidden sm:inline">Keywords</span>
            </TabsTrigger>
            <TabsTrigger value="semantic" className="gap-2 text-xs">
              <Target className="w-4 h-4" />
              <span className="hidden sm:inline">Semantic</span>
            </TabsTrigger>
            <TabsTrigger value="actions" className="gap-2 text-xs">
              <CheckCircle className="w-4 h-4" />
              <span className="hidden sm:inline">Actions</span>
            </TabsTrigger>
            <TabsTrigger value="ats" className="gap-2 text-xs">
              <AlertCircle className="w-4 h-4" />
              <span className="hidden sm:inline">ATS</span>
            </TabsTrigger>
          </TabsList>

          <div className="mt-4">
            {/* Skills Tab */}
            <TabsContent value="skills" className="space-y-4">
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
              >
                <SkillGapChart skillGaps={data.skillGaps} />
              </motion.div>
            </TabsContent>

            {/* Keywords Tab */}
            <TabsContent value="keywords" className="space-y-4">
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
              >
                <KeywordAnalysis
                  matchedKeywords={data.matchedKeywords}
                  missingKeywords={data.missingKeywords}
                  weakKeywords={data.weakKeywords}
                  keywordMatches={data.keywordMatches}
                />
              </motion.div>
            </TabsContent>

            {/* Semantic Tab */}
            <TabsContent value="semantic" className="space-y-4">
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
              >
                <SemanticMatches semanticMatches={data.semanticMatches} />
              </motion.div>
            </TabsContent>

            {/* Actions Tab */}
            <TabsContent value="actions" className="space-y-4">
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
              >
                <ActionPlan actionItems={data.actionPlan} />
              </motion.div>
            </TabsContent>

            {/* ATS Tab */}
            <TabsContent value="ats" className="space-y-4">
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
              >
                <ATSScore atsMetrics={data.atsMetrics} />
              </motion.div>
            </TabsContent>
          </div>
        </Tabs>
      </motion.div>

      {/* Quick Stats */}
      <motion.div variants={item} className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="p-4 rounded-lg bg-muted border border-border">
          <p className="text-xs text-muted-foreground mb-1">Matched Keywords</p>
          <p className="text-2xl font-bold text-green-500">
            {data.matchedKeywords.length}
          </p>
        </div>
        <div className="p-4 rounded-lg bg-muted border border-border">
          <p className="text-xs text-muted-foreground mb-1">Missing Keywords</p>
          <p className="text-2xl font-bold text-red-500">
            {data.missingKeywords.length}
          </p>
        </div>
        <div className="p-4 rounded-lg bg-muted border border-border">
          <p className="text-xs text-muted-foreground mb-1">Action Items</p>
          <p className="text-2xl font-bold text-blue-500">
            {data.actionPlan.length}
          </p>
        </div>
        <div className="p-4 rounded-lg bg-muted border border-border">
          <p className="text-xs text-muted-foreground mb-1">ATS Score</p>
          <p className="text-2xl font-bold text-purple-500">
            {Math.round(data.atsMetrics.overallScore)}%
          </p>
        </div>
      </motion.div>
    </motion.div>
  )
}
