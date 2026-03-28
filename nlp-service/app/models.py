"""
Pydantic models for the Resume-to-Job-Description Gap Analyzer API.
"""

from pydantic import BaseModel, Field
from typing import List, Optional


class ResumeData(BaseModel):
    """Resume information structure."""
    text: str = Field(..., description="Full resume text content")
    skills: List[str] = Field(default_factory=list, description="Extracted or provided skills list")
    experience_sections: Optional[List[str]] = Field(None, description="Work experience sections")


class JobDescription(BaseModel):
    """Job description structure."""
    text: str = Field(..., description="Full job description text")
    required_skills: List[str] = Field(default_factory=list, description="Required skills")
    preferred_skills: List[str] = Field(default_factory=list, description="Preferred/nice-to-have skills")
    responsibilities: Optional[List[str]] = Field(None, description="Job responsibilities")


class SkillGap(BaseModel):
    """Represents a single skill gap identified in the analysis."""
    skill_name: str = Field(..., description="Name of the skill with a gap")
    gap_type: str = Field(..., description="Type of gap: missing, weak, or semantic_match")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence level of the gap identification (0-1)")
    recommendation: str = Field(..., description="Specific recommendation for addressing this gap")
    importance: str = Field(..., description="Importance level: critical, high, medium, or low")


class SemanticMatch(BaseModel):
    """Represents semantically similar terms found in resume and job description."""
    resume_term: str = Field(..., description="Term found in resume")
    jd_term: str = Field(..., description="Term found in job description")
    similarity_score: float = Field(..., ge=0.0, le=1.0, description="Semantic similarity score (0-1)")
    explanation: str = Field(..., description="Explanation of the semantic relationship")


class ActionItem(BaseModel):
    """Concrete action item for improving resume match."""
    priority: str = Field(..., description="Priority level: high, medium, or low")
    category: str = Field(..., description="Category: add_keyword, emphasize, remove, reword, or restructure")
    action: str = Field(..., description="Brief action description")
    details: str = Field(..., description="Detailed explanation of the action")
    estimated_impact: str = Field(..., description="Expected impact on match score: high, medium, or low")


class AnalysisResponse(BaseModel):
    """Complete analysis response for resume-to-job-description gap analysis."""
    overall_match_score: float = Field(..., ge=0, le=100, description="Overall match score (0-100)")
    skill_gaps: List[SkillGap] = Field(..., description="List of identified skill gaps")
    keyword_matches: List[str] = Field(..., description="Keywords/skills found in both resume and JD")
    missing_keywords: List[str] = Field(..., description="Important keywords from JD missing in resume")
    semantic_matches: List[SemanticMatch] = Field(..., description="Semantically similar terms")
    experience_alignment: dict = Field(..., description="Analysis of experience level alignment")
    ats_score: float = Field(..., ge=0, le=100, description="ATS compatibility score (0-100)")
    action_plan: List[ActionItem] = Field(..., description="Prioritized list of recommended actions")


class AnalysisRequest(BaseModel):
    """Request model for resume-to-job-description analysis."""
    resume_text: str = Field(..., description="Full text content of the resume")
    job_description_text: str = Field(..., description="Full text content of the job description")


class KeywordExtractionRequest(BaseModel):
    """Request model for keyword extraction."""
    text: str = Field(..., description="Text to extract keywords from")


class KeywordExtractionResponse(BaseModel):
    """Response model for keyword extraction."""
    keywords: List[str] = Field(..., description="Extracted keywords and skills")
    categories: dict = Field(..., description="Keywords grouped by category")


class SemanticSimilarityRequest(BaseModel):
    """Request model for semantic similarity comparison."""
    text1: str = Field(..., description="First text for comparison")
    text2: str = Field(..., description="Second text for comparison")


class SemanticSimilarityResponse(BaseModel):
    """Response model for semantic similarity comparison."""
    similarity_score: float = Field(..., ge=0.0, le=1.0, description="Similarity score (0-1)")
    explanation: str = Field(..., description="Explanation of the similarity result")


class HealthCheckResponse(BaseModel):
    """Response model for health check."""
    status: str = Field(..., description="Service status")
    model_loaded: bool = Field(..., description="Whether the embedding model is loaded")
    version: str = Field(..., description="API version")
