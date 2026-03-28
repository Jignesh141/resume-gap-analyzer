export interface SkillGap {
  skill: string
  status: 'MATCHED' | 'WEAK' | 'MISSING'
  relevanceScore: number
  matchPercentage: number
}

export interface KeywordMatch {
  keyword: string
  matched: boolean
  frequency: number
  priority: 'HIGH' | 'MEDIUM' | 'LOW'
}

export interface SemanticMatch {
  resumeTerm: string
  jobDescriptionTerm: string
  similarityScore: number
  explanation: string
}

export interface ActionItem {
  id: string
  title: string
  description: string
  priority: 'HIGH' | 'MEDIUM' | 'LOW'
  actionType: 'ADD' | 'EMPHASIZE' | 'REMOVE' | 'REWORD'
  estimatedImpact: number
  completed?: boolean
}

export interface ATSMetrics {
  overallScore: number
  keywordOptimization: number
  formatting: number
  structureScore: number
  issues: string[]
  recommendations: string[]
}

export interface AnalysisResponse {
  overallMatchScore: number
  skillGaps: SkillGap[]
  keywordMatches: KeywordMatch[]
  semanticMatches: SemanticMatch[]
  actionPlan: ActionItem[]
  atsMetrics: ATSMetrics
  matchedKeywords: string[]
  missingKeywords: string[]
  weakKeywords: string[]
  analysisTimestamp: string
}

export interface UploadState {
  resumeFile?: File
  resumeText: string
  jobDescription: string
}

export interface LoadingMessage {
  message: string
  progress: number
}
