import axios from 'axios'
import { AnalysisResponse, SkillGap, SemanticMatch, ActionItem, ATSMetrics } from '@/types'

const API_BASE_URL = '/api'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
})

// Raw shape returned by the backend (snake_case, matching NLP service output)
interface RawSkillGap {
  skill_name: string
  gap_type: string        // 'missing' | 'weak'
  confidence: number      // 0.0 – 1.0
  recommendation: string
  importance: string      // 'critical' | 'high' | 'medium' | 'low'
}

interface RawSemanticMatch {
  resume_term: string
  jd_term: string
  similarity_score: number
  explanation: string
}

interface RawActionItem {
  priority: string        // 'high' | 'medium' | 'low'
  category: string        // 'add_keyword' | 'emphasize' | 'remove' | 'reword' | 'restructure'
  action: string
  details: string
  estimated_impact: string  // 'high' | 'medium' | 'low'
}

interface RawAnalysisResponse {
  overall_match_score: number
  skill_gaps: RawSkillGap[]
  keyword_matches: string[]
  missing_keywords: string[]
  semantic_matches: RawSemanticMatch[]
  experience_alignment: Record<string, unknown>
  ats_score: number
  action_plan: RawActionItem[]
}

// Map raw API response → frontend types that components expect
function transformResponse(raw: RawAnalysisResponse): AnalysisResponse {
  const skillGaps: SkillGap[] = raw.skill_gaps.map((g) => ({
    skill: g.skill_name,
    status: g.gap_type === 'missing' ? 'MISSING' : g.gap_type === 'weak' ? 'WEAK' : 'MATCHED',
    relevanceScore: Math.round(g.confidence * 100),
    matchPercentage: Math.round(g.confidence * 100),
  }))

  const semanticMatches: SemanticMatch[] = raw.semantic_matches.map((m) => ({
    resumeTerm: m.resume_term,
    jobDescriptionTerm: m.jd_term,
    similarityScore: m.similarity_score,
    explanation: m.explanation,
  }))

  const impactMap: Record<string, number> = { high: 75, medium: 50, low: 25 }
  const categoryToActionType: Record<string, ActionItem['actionType']> = {
    add_keyword: 'ADD',
    emphasize: 'EMPHASIZE',
    remove: 'REMOVE',
    reword: 'REWORD',
    restructure: 'REWORD',
  }

  const actionPlan: ActionItem[] = raw.action_plan.map((a, i) => ({
    id: `action-${i}`,
    title: a.action,
    description: a.details,
    priority: a.priority.toUpperCase() as ActionItem['priority'],
    actionType: categoryToActionType[a.category] ?? 'EMPHASIZE',
    estimatedImpact: impactMap[a.estimated_impact] ?? 30,
  }))

  // Derive ATS sub-scores from the single ats_score
  const atsScore = raw.ats_score
  const atsMetrics: ATSMetrics = {
    overallScore: atsScore,
    keywordOptimization: Math.min(100, atsScore + (raw.keyword_matches.length > 10 ? 10 : -5)),
    formatting: Math.min(100, atsScore + 5),
    structureScore: Math.min(100, atsScore - 5),
    issues: raw.missing_keywords.slice(0, 5).map(
      (kw) => `Missing keyword: "${kw}" — appears in the job description but not in your resume`
    ),
    recommendations: raw.keyword_matches.slice(0, 3).map(
      (kw) => `Good: "${kw}" is present and matches the job description`
    ),
  }

  return {
    overallMatchScore: raw.overall_match_score,
    skillGaps,
    keywordMatches: [],           // not used by KeywordAnalysis (uses matchedKeywords instead)
    semanticMatches,
    actionPlan,
    atsMetrics,
    matchedKeywords: raw.keyword_matches,
    missingKeywords: raw.missing_keywords,
    weakKeywords: raw.skill_gaps
      .filter((g) => g.gap_type === 'weak')
      .map((g) => g.skill_name),
    analysisTimestamp: new Date().toISOString(),
  }
}

export const analyzeResume = async (
  file: File,
  jobDescription: string
): Promise<AnalysisResponse> => {
  const formData = new FormData()
  formData.append('resume', file)           // controller expects @RequestPart("resume")
  formData.append('jobDescription', jobDescription)

  const response = await apiClient.post<RawAnalysisResponse>(
    '/analyze',
    formData,
    {
      headers: { 'Content-Type': 'multipart/form-data' },
    }
  )
  return transformResponse(response.data)
}

export const analyzeResumeText = async (
  resumeText: string,
  jobDescription: string
): Promise<AnalysisResponse> => {
  const response = await apiClient.post<RawAnalysisResponse>(
    '/analyze/text',              // controller maps to POST /api/analyze/text
    { resumeText, jobDescription }
  )
  return transformResponse(response.data)
}
