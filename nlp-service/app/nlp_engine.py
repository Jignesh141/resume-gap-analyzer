"""
Core NLP engine for resume-to-job-description gap analysis.
Uses sentence-transformers for semantic similarity and custom keyword extraction.
"""

import re
import logging
from typing import List, Set, Dict, Tuple
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

from .skills_dictionary import SKILLS_DICTIONARY, SKILLS_FLAT, ALL_SKILLS, ATS_KEYWORDS, get_skill_canonical_name

logger = logging.getLogger(__name__)


class NLPEngine:
    """Core NLP engine for gap analysis."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the NLP engine with a sentence-transformers model.

        Args:
            model_name: Name of the sentence-transformers model to use
        """
        self.model_name = model_name
        self.model = None
        self.skill_patterns = self._compile_skill_patterns()
        self.experience_patterns = self._compile_experience_patterns()

    def load_model(self) -> None:
        """Load the sentence-transformers model."""
        try:
            logger.info(f"Loading model: {self.model_name}")
            self.model = SentenceTransformer(self.model_name)
            logger.info("Model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise

    def _compile_skill_patterns(self) -> Dict[str, re.Pattern]:
        """Compile regex patterns for common skill keywords."""
        patterns = {
            # Programming languages with context
            "programming": re.compile(
                r"\b(python|java(?!script)|javascript|typescript|c\+\+|c#|go|rust|kotlin|swift|php|ruby|r language|matlab|scala|clojure|haskell|perl|bash|shell script|sql)\b",
                re.IGNORECASE
            ),
            # Web frameworks
            "frameworks": re.compile(
                r"\b(react|vue|angular|django|flask|fastapi|express|spring|asp\.net|\.net|rails|laravel|symfony|ember|meteor|nest|svelte|gin)\b",
                re.IGNORECASE
            ),
            # Databases
            "databases": re.compile(
                r"\b(postgresql|postgres|mysql|mongodb|oracle|redis|elasticsearch|dynamodb|cassandra|firestore|firebase|couchdb|mariadb|neo4j|influxdb|timescaledb)\b",
                re.IGNORECASE
            ),
            # Cloud platforms
            "cloud": re.compile(
                r"\b(aws|amazon web services|azure|google cloud|gcp|heroku|digitalocean|linode)\b",
                re.IGNORECASE
            ),
            # Containerization
            "containers": re.compile(
                r"\b(docker|kubernetes|k8s|k8|podman|openshift)\b",
                re.IGNORECASE
            ),
            # DevOps and CI/CD
            "devops": re.compile(
                r"\b(jenkins|gitlab ci|github actions|circleci|terraform|ansible|prometheus|grafana|elk|datadog)\b",
                re.IGNORECASE
            ),
            # Version control
            "vcs": re.compile(
                r"\b(git|github|gitlab|bitbucket|svn|subversion)\b",
                re.IGNORECASE
            ),
            # Message queues
            "messaging": re.compile(
                r"\b(rabbitmq|kafka|activemq|nats|pubsub)\b",
                re.IGNORECASE
            ),
            # Data technologies
            "data": re.compile(
                r"\b(hadoop|spark|hive|airflow|databricks|snowflake|bigquery|redshift|pandas|numpy)\b",
                re.IGNORECASE
            ),
            # Machine Learning
            "ml": re.compile(
                r"\b(tensorflow|pytorch|scikit-learn|sklearn|keras|opencv|nltk|spacy|xgboost|lightgbm|hugging face)\b",
                re.IGNORECASE
            ),
            # Testing
            "testing": re.compile(
                r"\b(junit|testng|pytest|mocha|jasmine|jest|cypress|selenium|appium|jmeter)\b",
                re.IGNORECASE
            ),
            # Architecture
            "architecture": re.compile(
                r"\b(microservices?|event-driven|cqrs|saga|hexagonal|clean architecture|domain-driven design|ddd)\b",
                re.IGNORECASE
            ),
            # Methodologies
            "methodologies": re.compile(
                r"\b(agile|scrum|kanban|waterfall|xp|extreme programming|lean|tdd|bdd|devops)\b",
                re.IGNORECASE
            ),
            # APIs and protocols
            "apis": re.compile(
                r"\b(rest(?:ful)?|graphql|grpc|soap|oauth|jwt|saml|websocket|mqtt|https?)\b",
                re.IGNORECASE
            ),
            # Other tools
            "tools": re.compile(
                r"\b(maven|gradle|npm|yarn|webpack|gulp|grunt|eslint|prettier)\b",
                re.IGNORECASE
            ),
        }
        return patterns

    def _compile_experience_patterns(self) -> Dict[str, re.Pattern]:
        """Compile regex patterns for experience matching."""
        patterns = {
            # Years of experience
            "years": re.compile(r"(\d+)\s*(?:\+)?\s*years?", re.IGNORECASE),
            # Job titles
            "job_titles": re.compile(
                r"\b(engineer|developer|architect|lead|manager|senior|junior|principal|staff)\b",
                re.IGNORECASE
            ),
            # Leadership indicators
            "leadership": re.compile(
                r"\b(led|manages?|managed|leading|led|oversaw|directed|supervised|mentored|coached)\b",
                re.IGNORECASE
            ),
            # Impact indicators
            "impact": re.compile(
                r"\b(improved|increased|reduced|optimized|accelerated|streamlined|enhanced|achieved)\b",
                re.IGNORECASE
            ),
        }
        return patterns

    def extract_keywords(self, text: str) -> Dict[str, List[str]]:
        """
        Extract keywords and skills from text using pattern matching.

        Args:
            text: Text to extract keywords from

        Returns:
            Dictionary with keywords grouped by category
        """
        keywords_by_category = {}

        # Extract using patterns
        for category, pattern in self.skill_patterns.items():
            matches = pattern.findall(text)
            if matches:
                # Normalize and deduplicate
                normalized = [get_skill_canonical_name(match) for match in matches]
                keywords_by_category[category] = list(set(normalized))

        # Add directly referenced skills from dictionary
        text_lower = text.lower()
        all_keywords = set()

        for skill in ALL_SKILLS:
            if re.search(r"\b" + re.escape(skill.lower()) + r"\b", text_lower):
                category = self._get_category_for_skill(skill)
                if category not in keywords_by_category:
                    keywords_by_category[category] = []
                keywords_by_category[category].append(skill)
                all_keywords.add(skill)

        # Ensure all categories exist even if empty
        for category in self.skill_patterns.keys():
            if category not in keywords_by_category:
                keywords_by_category[category] = []

        return keywords_by_category

    def _get_category_for_skill(self, skill: str) -> str:
        """Get the category for a given skill."""
        for category, skills in SKILLS_DICTIONARY.items():
            if skill in skills:
                return category
        return "other"

    def compute_semantic_similarity(self, text1: str, text2: str) -> float:
        """
        Compute semantic similarity between two texts using embeddings.

        Args:
            text1: First text
            text2: Second text

        Returns:
            Similarity score between 0 and 1
        """
        if not self.model:
            logger.error("Model not loaded. Call load_model() first.")
            return 0.0

        try:
            # Get embeddings
            embeddings1 = self.model.encode(text1, convert_to_tensor=False)
            embeddings2 = self.model.encode(text2, convert_to_tensor=False)

            # Compute cosine similarity
            similarity = cosine_similarity(
                [embeddings1],
                [embeddings2]
            )[0][0]

            return float(similarity)
        except Exception as e:
            logger.error(f"Error computing semantic similarity: {e}")
            return 0.0

    def find_skill_gaps(
        self,
        resume_skills: List[str],
        jd_required_skills: List[str],
        jd_preferred_skills: List[str],
    ) -> Tuple[List[Dict], List[str]]:
        """
        Identify skill gaps between resume and job description.

        Args:
            resume_skills: Skills found in resume
            jd_required_skills: Required skills from JD
            jd_preferred_skills: Preferred skills from JD

        Returns:
            Tuple of (gaps list, matched skills list)
        """
        resume_skills_normalized = set(get_skill_canonical_name(s) for s in resume_skills)
        jd_required_normalized = set(get_skill_canonical_name(s) for s in jd_required_skills)
        jd_preferred_normalized = set(get_skill_canonical_name(s) for s in jd_preferred_skills)

        gaps = []
        matched = list(resume_skills_normalized & (jd_required_normalized | jd_preferred_normalized))

        # Find missing required skills
        missing_required = jd_required_normalized - resume_skills_normalized
        for skill in missing_required:
            gaps.append({
                "skill_name": skill,
                "gap_type": "missing",
                "importance": "critical",
                "confidence": 0.95,
            })

        # Find missing preferred skills
        missing_preferred = jd_preferred_normalized - resume_skills_normalized - missing_required
        for skill in missing_preferred:
            gaps.append({
                "skill_name": skill,
                "gap_type": "missing",
                "importance": "high",
                "confidence": 0.95,
            })

        return gaps, matched

    def find_semantic_matches(
        self,
        resume_text: str,
        jd_text: str,
        resume_skills: List[str],
        jd_skills: List[str],
    ) -> List[Dict]:
        """
        Find semantically similar terms between resume and JD.

        Args:
            resume_text: Full resume text
            jd_text: Full job description text
            resume_skills: Skills from resume
            jd_skills: Skills from JD

        Returns:
            List of semantic matches
        """
        matches = []

        if not self.model:
            return matches

        try:
            # For skill-based semantic matching
            resume_skills_set = set(get_skill_canonical_name(s) for s in resume_skills)
            jd_skills_set = set(get_skill_canonical_name(s) for s in jd_skills)

            # Find skills that might be semantically related
            missing_skills = jd_skills_set - resume_skills_set

            if not missing_skills:
                return matches

            # Get embeddings for semantic comparison
            for missing_skill in list(missing_skills)[:10]:  # Limit to top 10
                missing_embeddings = self.model.encode(missing_skill, convert_to_tensor=False)

                for resume_skill in list(resume_skills_set)[:15]:  # Limit comparisons
                    resume_embeddings = self.model.encode(resume_skill, convert_to_tensor=False)
                    similarity = cosine_similarity(
                        [resume_embeddings],
                        [missing_embeddings]
                    )[0][0]

                    # Include if similarity is high but not exact match
                    if 0.65 < similarity < 0.99:
                        matches.append({
                            "resume_term": resume_skill,
                            "jd_term": missing_skill,
                            "similarity_score": float(similarity),
                            "explanation": self._explain_semantic_match(resume_skill, missing_skill, similarity),
                        })

            # Sort by similarity score descending
            matches.sort(key=lambda x: x["similarity_score"], reverse=True)
            return matches[:20]  # Return top 20

        except Exception as e:
            logger.error(f"Error finding semantic matches: {e}")
            return matches

    def _explain_semantic_match(self, term1: str, term2: str, similarity: float) -> str:
        """Generate an explanation for a semantic match."""
        if similarity > 0.85:
            return f"'{term1}' and '{term2}' are highly similar concepts in software development"
        elif similarity > 0.75:
            return f"'{term1}' demonstrates related skills to '{term2}'"
        else:
            return f"'{term1}' has conceptual overlap with '{term2}'"

    def extract_years_of_experience(self, text: str) -> List[int]:
        """
        Extract years of experience from text.

        Args:
            text: Text to extract from

        Returns:
            List of extracted years
        """
        years = []
        matches = self.experience_patterns["years"].findall(text)
        for match in matches:
            try:
                years.append(int(match))
            except ValueError:
                continue
        return years

    def detect_leadership_experience(self, text: str) -> bool:
        """
        Detect if resume mentions leadership experience.

        Args:
            text: Resume text

        Returns:
            True if leadership experience detected
        """
        matches = self.experience_patterns["leadership"].findall(text)
        return len(matches) > 0

    def compute_ats_score(self, resume_text: str, jd_text: str) -> float:
        """
        Compute ATS (Applicant Tracking System) compatibility score.

        Args:
            resume_text: Resume text
            jd_text: Job description text

        Returns:
            ATS score between 0 and 100
        """
        score = 0.0
        resume_lower = resume_text.lower()
        jd_lower = jd_text.lower()

        # Extract important keywords from JD
        jd_keywords = set()
        for category, keywords in ATS_KEYWORDS.items():
            for keyword in keywords:
                if keyword in jd_lower:
                    jd_keywords.add(keyword)

        if not jd_keywords:
            return 50.0  # Default score if no keywords found

        # Check how many JD keywords are in resume
        matches = 0
        for keyword in jd_keywords:
            if keyword in resume_lower:
                matches += 1

        # Calculate score as percentage of JD keywords found
        keyword_score = (matches / len(jd_keywords)) * 80  # Up to 80 points for keywords

        # Bonus points for formatting
        formatting_score = 0.0

        # Check for common ATS-friendly formatting
        if any(section in resume_lower for section in ["skills", "experience", "education", "summary"]):
            formatting_score += 10

        # Check for quantified results
        if any(metric in resume_lower for metric in ["improved", "increased", "reduced", "optimized"]):
            formatting_score += 5

        # Check for technical depth
        technical_keywords = sum(1 for keyword in resume_lower.split() if keyword in SKILLS_FLAT)
        if technical_keywords > 10:
            formatting_score += 5

        total_score = keyword_score + formatting_score
        return min(100.0, total_score)

    def generate_action_plan(
        self,
        gaps: List[Dict],
        matched_skills: List[str],
        semantic_matches: List[Dict],
        resume_text: str,
        jd_text: str,
        ats_score: float,
    ) -> List[Dict]:
        """
        Generate a prioritized action plan for improving resume match.

        Args:
            gaps: Skill gaps identified
            matched_skills: Skills that already match
            semantic_matches: Semantically similar skills
            resume_text: Resume text
            jd_text: Job description text
            ats_score: Current ATS score

        Returns:
            List of action items
        """
        actions = []

        # Priority 1: Add critical missing keywords
        for gap in gaps:
            if gap["importance"] == "critical":
                actions.append({
                    "priority": "high",
                    "category": "add_keyword",
                    "action": f"Add '{gap['skill_name']}' skill to resume",
                    "details": f"'{gap['skill_name']}' is a required skill for this role. Add it to your skills section and mention relevant projects or experience.",
                    "estimated_impact": "high",
                })

        # Priority 2: Emphasize matched skills
        if matched_skills:
            actions.append({
                "priority": "high",
                "category": "emphasize",
                "action": "Emphasize matched skills in context",
                "details": f"You have {len(matched_skills)} matching skills. Ensure they're highlighted with specific examples: {', '.join(matched_skills[:5])}",
                "estimated_impact": "high",
            })

        # Priority 3: Leverage semantic matches
        if semantic_matches:
            for match in semantic_matches[:3]:
                actions.append({
                    "priority": "medium",
                    "category": "reword",
                    "action": f"Emphasize '{match['resume_term']}' as related to '{match['jd_term']}'",
                    "details": f"Your '{match['resume_term']}' experience is semantically similar to the required '{match['jd_term']}'. Add a note explaining this connection.",
                    "estimated_impact": "medium",
                })

        # Priority 4: ATS optimization
        if ats_score < 70:
            actions.append({
                "priority": "high",
                "category": "restructure",
                "action": "Optimize resume for ATS scanning",
                "details": "Your resume's ATS score is low. Use standard section headers (Skills, Experience, Education), avoid graphics/tables, use keyword-rich bullet points, and ensure consistent formatting.",
                "estimated_impact": "high",
            })

        # Priority 5: Add quantified results
        if not any(word in resume_text.lower() for word in ["improved", "increased", "reduced", "optimized"]):
            actions.append({
                "priority": "medium",
                "category": "add_keyword",
                "action": "Add quantified results to bullet points",
                "details": "Enhance your accomplishments with metrics (e.g., 'improved performance by 40%', 'reduced latency from 500ms to 100ms'). This strengthens both ATS and human review.",
                "estimated_impact": "medium",
            })

        # Priority 6: Leadership emphasis if JD mentions it
        if "lead" in jd_text.lower() or "manage" in jd_text.lower():
            if not self.detect_leadership_experience(resume_text):
                actions.append({
                    "priority": "medium",
                    "category": "add_keyword",
                    "action": "Highlight any leadership or mentoring experience",
                    "details": "The JD emphasizes leadership. Include examples of leading projects, mentoring team members, or managing initiatives.",
                    "estimated_impact": "medium",
                })

        # Sort by priority
        priority_order = {"high": 0, "medium": 1, "low": 2}
        actions.sort(key=lambda x: priority_order.get(x["priority"], 3))

        return actions

    def calculate_overall_match_score(
        self,
        resume_skills: List[str],
        jd_required_skills: List[str],
        jd_preferred_skills: List[str],
        matched_count: int,
        gaps_count: int,
        semantic_matches_count: int,
        ats_score: float,
    ) -> float:
        """
        Calculate an overall match score (0-100).

        Args:
            resume_skills: Skills in resume
            jd_required_skills: Required skills
            jd_preferred_skills: Preferred skills
            matched_count: Number of matched skills
            gaps_count: Number of skill gaps
            semantic_matches_count: Number of semantic matches
            ats_score: ATS compatibility score

        Returns:
            Overall match score (0-100)
        """
        # Calculate skill match percentage
        total_jd_skills = len(set(get_skill_canonical_name(s) for s in jd_required_skills + jd_preferred_skills))

        if total_jd_skills == 0:
            skill_match_score = 50.0
        else:
            # Direct matches count more heavily
            direct_match_percentage = (matched_count / total_jd_skills) * 100
            # Semantic matches count for less
            semantic_percentage = (semantic_matches_count / total_jd_skills) * 15

            skill_match_score = min(100.0, direct_match_percentage + semantic_percentage)

        # Calculate gap penalty
        required_count = len(jd_required_skills)
        if required_count > 0:
            critical_gaps = sum(1 for gap in [{"importance": "critical"}] if gap["importance"] == "critical")
            gap_penalty = (critical_gaps / required_count) * 30
        else:
            gap_penalty = 0

        # Combine scores: 60% skills, 20% ATS, 20% gap penalty
        overall_score = (skill_match_score * 0.60) + (ats_score * 0.20) - gap_penalty

        return max(0.0, min(100.0, overall_score))
