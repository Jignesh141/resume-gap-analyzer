"""
API routes for the Resume-to-Job-Description Gap Analyzer.
"""

import logging
from fastapi import APIRouter, HTTPException
from .models import (
    AnalysisRequest,
    AnalysisResponse,
    SkillGap,
    SemanticMatch,
    ActionItem,
    KeywordExtractionRequest,
    KeywordExtractionResponse,
    SemanticSimilarityRequest,
    SemanticSimilarityResponse,
    HealthCheckResponse,
)
from .nlp_engine import NLPEngine

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1")

# Global NLP engine instance
nlp_engine = None


def set_nlp_engine(engine: NLPEngine) -> None:
    """Set the NLP engine instance."""
    global nlp_engine
    nlp_engine = engine


@router.get("/health", response_model=HealthCheckResponse)
async def health_check() -> HealthCheckResponse:
    """Health check endpoint."""
    if nlp_engine is None:
        raise HTTPException(status_code=500, detail="NLP engine not initialized")

    return HealthCheckResponse(
        status="healthy",
        model_loaded=nlp_engine.model is not None,
        version="1.0.0",
    )


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_resume(request: AnalysisRequest) -> AnalysisResponse:
    """
    Perform comprehensive gap analysis between resume and job description.

    Args:
        request: Analysis request containing resume and job description text

    Returns:
        Complete analysis with gaps, matches, and action plan
    """
    if nlp_engine is None or nlp_engine.model is None:
        raise HTTPException(status_code=500, detail="NLP engine not initialized")

    try:
        # Extract keywords from both texts
        resume_keywords = nlp_engine.extract_keywords(request.resume_text)
        jd_keywords = nlp_engine.extract_keywords(request.job_description_text)

        # Flatten keyword lists
        all_resume_skills = []
        for category_skills in resume_keywords.values():
            all_resume_skills.extend(category_skills)
        all_resume_skills = list(set(all_resume_skills))

        all_jd_skills = []
        for category_skills in jd_keywords.values():
            all_jd_skills.extend(category_skills)
        all_jd_skills = list(set(all_jd_skills))

        # Find skill gaps
        gaps_list, matched_skills = nlp_engine.find_skill_gaps(
            all_resume_skills,
            all_jd_skills,  # Treat all JD skills as required for initial analysis
            [],
        )

        # Find semantic matches
        semantic_matches_list = nlp_engine.find_semantic_matches(
            request.resume_text,
            request.job_description_text,
            all_resume_skills,
            all_jd_skills,
        )

        # Compute ATS score
        ats_score = nlp_engine.compute_ats_score(request.resume_text, request.job_description_text)

        # Calculate overall match score
        overall_score = nlp_engine.calculate_overall_match_score(
            all_resume_skills,
            all_jd_skills,
            [],
            len(matched_skills),
            len(gaps_list),
            len(semantic_matches_list),
            ats_score,
        )

        # Generate action plan
        action_plan_list = nlp_engine.generate_action_plan(
            gaps_list,
            matched_skills,
            semantic_matches_list,
            request.resume_text,
            request.job_description_text,
            ats_score,
        )

        # Extract experience level alignment
        resume_years = nlp_engine.extract_years_of_experience(request.resume_text)
        jd_years = nlp_engine.extract_years_of_experience(request.job_description_text)

        experience_alignment = {
            "resume_years": resume_years,
            "required_years": jd_years,
            "leadership_mentioned": nlp_engine.detect_leadership_experience(request.resume_text),
        }

        # Build skill gaps response objects
        skill_gaps_response = []
        for gap in gaps_list[:15]:  # Limit to top 15 gaps
            recommendation = f"Add '{gap['skill_name']}' to your resume with relevant projects or experience."
            if gap["gap_type"] == "missing":
                if gap["importance"] == "critical":
                    recommendation = f"'{gap['skill_name']}' is a required skill. Add evidence of this skill in your experience section with specific examples."
                else:
                    recommendation = f"Consider adding '{gap['skill_name']}' to strengthen your candidacy, with concrete examples from your projects."

            skill_gaps_response.append(
                SkillGap(
                    skill_name=gap["skill_name"],
                    gap_type=gap["gap_type"],
                    confidence=gap["confidence"],
                    recommendation=recommendation,
                    importance=gap["importance"],
                )
            )

        # Build semantic matches response objects
        semantic_matches_response = [
            SemanticMatch(
                resume_term=match["resume_term"],
                jd_term=match["jd_term"],
                similarity_score=match["similarity_score"],
                explanation=match["explanation"],
            )
            for match in semantic_matches_list[:10]
        ]

        # Build action items response objects
        action_items_response = [
            ActionItem(
                priority=action["priority"],
                category=action["category"],
                action=action["action"],
                details=action["details"],
                estimated_impact=action["estimated_impact"],
            )
            for action in action_plan_list[:15]
        ]

        return AnalysisResponse(
            overall_match_score=overall_score,
            skill_gaps=skill_gaps_response,
            keyword_matches=matched_skills[:30],
            missing_keywords=[gap["skill_name"] for gap in gaps_list[:20] if gap["gap_type"] == "missing"],
            semantic_matches=semantic_matches_response,
            experience_alignment=experience_alignment,
            ats_score=ats_score,
            action_plan=action_items_response,
        )

    except Exception as e:
        logger.error(f"Error during analysis: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.post("/extract-keywords", response_model=KeywordExtractionResponse)
async def extract_keywords(request: KeywordExtractionRequest) -> KeywordExtractionResponse:
    """
    Extract keywords and skills from text.

    Args:
        request: Text to extract keywords from

    Returns:
        Extracted keywords grouped by category
    """
    if nlp_engine is None:
        raise HTTPException(status_code=500, detail="NLP engine not initialized")

    try:
        keywords_by_category = nlp_engine.extract_keywords(request.text)

        # Flatten for the keywords list
        all_keywords = []
        for category_keywords in keywords_by_category.values():
            all_keywords.extend(category_keywords)
        all_keywords = list(set(all_keywords))

        return KeywordExtractionResponse(
            keywords=all_keywords,
            categories=keywords_by_category,
        )

    except Exception as e:
        logger.error(f"Error extracting keywords: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Keyword extraction failed: {str(e)}")


@router.post("/semantic-similarity", response_model=SemanticSimilarityResponse)
async def semantic_similarity(request: SemanticSimilarityRequest) -> SemanticSimilarityResponse:
    """
    Compute semantic similarity between two texts.

    Args:
        request: Two texts to compare

    Returns:
        Similarity score and explanation
    """
    if nlp_engine is None or nlp_engine.model is None:
        raise HTTPException(status_code=500, detail="NLP engine not initialized")

    try:
        similarity_score = nlp_engine.compute_semantic_similarity(request.text1, request.text2)

        if similarity_score > 0.85:
            explanation = "Texts are highly similar in meaning"
        elif similarity_score > 0.70:
            explanation = "Texts have significant semantic overlap"
        elif similarity_score > 0.50:
            explanation = "Texts share some conceptual similarities"
        else:
            explanation = "Texts have low semantic similarity"

        return SemanticSimilarityResponse(
            similarity_score=similarity_score,
            explanation=explanation,
        )

    except Exception as e:
        logger.error(f"Error computing semantic similarity: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Similarity computation failed: {str(e)}")
