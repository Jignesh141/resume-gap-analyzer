# NLP Microservice API Documentation

## Overview

The Resume-to-Job-Description Gap Analyzer NLP microservice provides REST API endpoints for analyzing gaps between resumes and job descriptions. The service uses advanced NLP techniques including semantic similarity, keyword extraction, and ATS scoring.

## Base URL

```
http://localhost:8000
http://nlp-service:8000  # Docker container hostname
```

## Authentication

Currently, no authentication is required. In production, implement:
- API Key authentication
- OAuth 2.0
- JWT tokens

## Content Type

All requests should include:
```
Content-Type: application/json
```

## Response Format

All responses are in JSON format with consistent structure.

### Success Response (200-299)
```json
{
  "status": "success",
  "data": { /* endpoint-specific data */ },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Error Response (4xx, 5xx)
```json
{
  "detail": "Error description",
  "status_code": 400,
  "timestamp": "2024-01-15T10:30:00Z"
}
```

---

## Endpoints

### 1. Health Check

Check service status and model initialization.

**Endpoint:** `GET /api/v1/health`

**Parameters:** None

**Request Example:**
```bash
curl -X GET http://localhost:8000/api/v1/health
```

**Response (200):**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "version": "1.0.0"
}
```

**Status Codes:**
- `200` - Service is healthy
- `500` - Service is unhealthy or model not loaded

---

### 2. Comprehensive Resume Analysis

Performs detailed analysis of resume against job description, identifying gaps, matches, and recommendations.

**Endpoint:** `POST /api/v1/analyze`

**Request Body:**
```json
{
  "resume_text": "string (required) - Full resume text content",
  "job_description_text": "string (required) - Full job description text"
}
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "Senior Software Engineer with 8 years of experience...",
    "job_description_text": "We are looking for a Senior Backend Engineer..."
  }'
```

**Response (200):**
```json
{
  "overall_match_score": 75.5,
  "skill_gaps": [
    {
      "skill_name": "Kubernetes",
      "gap_type": "missing",
      "confidence": 0.95,
      "recommendation": "Kubernetes is a critical skill for this role. Add evidence of container orchestration experience with specific projects.",
      "importance": "critical"
    },
    {
      "skill_name": "gRPC",
      "gap_type": "missing",
      "confidence": 0.92,
      "recommendation": "Consider adding gRPC experience to strengthen your candidacy with concrete implementation examples.",
      "importance": "high"
    }
  ],
  "keyword_matches": [
    "Python",
    "Docker",
    "AWS",
    "PostgreSQL",
    "Microservices",
    "Linux",
    "CI/CD"
  ],
  "missing_keywords": [
    "Kubernetes",
    "gRPC",
    "Terraform",
    "Helm"
  ],
  "semantic_matches": [
    {
      "resume_term": "Built distributed caching layer",
      "jd_term": "Redis expertise",
      "similarity_score": 0.78,
      "explanation": "Your caching experience demonstrates understanding of Redis-like technologies"
    },
    {
      "resume_term": "Event-driven architecture",
      "jd_term": "Kafka experience",
      "similarity_score": 0.75,
      "explanation": "Event-driven architecture aligns with Kafka message streaming concepts"
    }
  ],
  "experience_alignment": {
    "resume_years": [3, 8],
    "required_years": [5],
    "leadership_mentioned": true
  },
  "ats_score": 72.0,
  "action_plan": [
    {
      "priority": "high",
      "category": "add_keyword",
      "action": "Add 'Kubernetes' skill to resume",
      "details": "Kubernetes is explicitly required. Add it to the Skills section and describe container orchestration projects. Example: 'Managed Kubernetes clusters with 50+ microservices, handling 1M+ requests daily'",
      "estimated_impact": "high"
    },
    {
      "priority": "high",
      "category": "emphasize",
      "action": "Highlight Docker expertise with quantified results",
      "details": "Docker matches the JD requirement. Enhance description: 'Containerized 25+ services, reducing deployment time from 2 hours to 15 minutes'",
      "estimated_impact": "high"
    },
    {
      "priority": "high",
      "category": "restructure",
      "action": "Optimize resume for ATS scanning",
      "details": "ATS score is 72/100. Use standard section headers, avoid graphics/tables, ensure consistent formatting, and use keyword-rich bullet points throughout.",
      "estimated_impact": "high"
    },
    {
      "priority": "medium",
      "category": "reword",
      "action": "Frame caching experience as Redis expertise",
      "details": "You mentioned 'distributed caching' which is similar to Redis. Reword as: 'Implemented Redis caching reducing database load by 40%, improving API response time from 800ms to 200ms'",
      "estimated_impact": "medium"
    },
    {
      "priority": "medium",
      "category": "add_keyword",
      "action": "Add 'gRPC' to your API experience section",
      "details": "gRPC is preferred. If you have experience with high-performance RPC, describe it: 'Implemented gRPC services for 5x faster inter-service communication compared to REST'",
      "estimated_impact": "medium"
    },
    {
      "priority": "medium",
      "category": "emphasize",
      "action": "Quantify your leadership impact",
      "details": "You have leadership experience. Make it specific: 'Led team of 6 engineers, mentored 3 junior developers, delivered 2 major features ahead of schedule'",
      "estimated_impact": "medium"
    }
  ]
}
```

**Response Fields:**

- **overall_match_score** (0-100): Combined score based on skills, experience, and ATS compatibility
- **skill_gaps** (array): Identified skill gaps with types: missing, weak, semantic_match
- **keyword_matches** (array): Keywords/skills appearing in both resume and JD
- **missing_keywords** (array): Important keywords from JD not found in resume
- **semantic_matches** (array): Conceptually related terms with different wording
- **experience_alignment** (object): Analysis of experience level and leadership indicators
- **ats_score** (0-100): How well resume passes ATS filters
- **action_plan** (array): Prioritized, concrete recommendations

**Status Codes:**
- `200` - Analysis successful
- `400` - Invalid request format
- `422` - Validation error
- `500` - Server error during analysis

**Error Response Example (400):**
```json
{
  "detail": "Input validation failed",
  "validation_errors": [
    {
      "loc": ["body", "resume_text"],
      "msg": "Field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

### 3. Keyword Extraction

Extract technical skills and keywords from any text.

**Endpoint:** `POST /api/v1/extract-keywords`

**Request Body:**
```json
{
  "text": "string (required) - Text to extract keywords from"
}
```

**Request Example:**
```bash
curl -X POST http://localhost:8000/api/v1/extract-keywords \
  -H "Content-Type: application/json" \
  -d '{
    "text": "5 years developing Python applications with Django, Flask, and FastAPI. Strong SQL and PostgreSQL experience. Proficient in Docker and Kubernetes. AWS certified."
  }'
```

**Response (200):**
```json
{
  "keywords": [
    "Python",
    "Django",
    "Flask",
    "FastAPI",
    "PostgreSQL",
    "Docker",
    "Kubernetes",
    "AWS"
  ],
  "categories": {
    "programming_languages": [
      "Python"
    ],
    "web_frameworks": [
      "Django",
      "Flask",
      "FastAPI"
    ],
    "databases": [
      "PostgreSQL"
    ],
    "cloud_platforms": [
      "AWS"
    ],
    "containerization": [
      "Docker",
      "Kubernetes"
    ],
    "frameworks": [],
    "devops": []
  }
}
```

**Response Fields:**

- **keywords** (array): All extracted keywords in normalized form
- **categories** (object): Keywords grouped by skill category

**Status Codes:**
- `200` - Extraction successful
- `400` - Invalid request
- `500` - Extraction error

---

### 4. Semantic Similarity

Compare semantic similarity between two texts (0-1 scale).

**Endpoint:** `POST /api/v1/semantic-similarity`

**Request Body:**
```json
{
  "text1": "string (required) - First text for comparison",
  "text2": "string (required) - Second text for comparison"
}
```

**Request Examples:**

Example 1 - High Similarity:
```bash
curl -X POST http://localhost:8000/api/v1/semantic-similarity \
  -H "Content-Type: application/json" \
  -d '{
    "text1": "Built microservices with Docker and Kubernetes",
    "text2": "Experience containerizing distributed applications with orchestration"
  }'
```

Response:
```json
{
  "similarity_score": 0.87,
  "explanation": "Texts have significant semantic overlap"
}
```

Example 2 - Moderate Similarity:
```bash
curl -X POST http://localhost:8000/api/v1/semantic-similarity \
  -H "Content-Type: application/json" \
  -d '{
    "text1": "Experience with NoSQL databases",
    "text2": "SQL and relational database design"
  }'
```

Response:
```json
{
  "similarity_score": 0.61,
  "explanation": "Texts share some conceptual similarities"
}
```

Example 3 - Low Similarity:
```bash
curl -X POST http://localhost:8000/api/v1/semantic-similarity \
  -H "Content-Type: application/json" \
  -d '{
    "text1": "Competitive Pokémon player",
    "text2": "Cloud infrastructure management"
  }'
```

Response:
```json
{
  "similarity_score": 0.12,
  "explanation": "Texts have low semantic similarity"
}
```

**Response Fields:**

- **similarity_score** (0.0-1.0): Semantic similarity measurement
  - 0.85-1.0: Highly similar
  - 0.70-0.85: Significant overlap
  - 0.50-0.70: Some similarities
  - 0.0-0.50: Low similarity
- **explanation** (string): Human-readable interpretation

**Status Codes:**
- `200` - Comparison successful
- `400` - Invalid request
- `500` - Processing error

---

## Root Endpoint

**Endpoint:** `GET /`

Returns service information and available endpoints.

**Response (200):**
```json
{
  "service": "Resume-to-Job-Description Gap Analyzer",
  "version": "1.0.0",
  "status": "running",
  "endpoints": {
    "health": "/api/v1/health",
    "analyze": "/api/v1/analyze",
    "extract_keywords": "/api/v1/extract-keywords",
    "semantic_similarity": "/api/v1/semantic-similarity"
  }
}
```

---

## Common Use Cases

### Use Case 1: Basic Resume Analysis
```bash
curl -X POST http://localhost:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "[Paste full resume text here]",
    "job_description_text": "[Paste full JD text here]"
  }' | jq .
```

### Use Case 2: Extract Skills from Resume
```bash
curl -X POST http://localhost:8000/api/v1/extract-keywords \
  -H "Content-Type: application/json" \
  -d '{"text": "[Resume text]"}' | jq .keywords
```

### Use Case 3: Compare Two Experience Descriptions
```bash
curl -X POST http://localhost:8000/api/v1/semantic-similarity \
  -H "Content-Type: application/json" \
  -d '{
    "text1": "Led microservices architecture migration",
    "text2": "Architected distributed system modernization"
  }' | jq .similarity_score
```

### Use Case 4: Spring Boot Integration Example
```java
@Service
public class ResumeAnalysisService {

    @Autowired
    private RestTemplate restTemplate;

    public AnalysisResponse analyzeResume(String resumeText, String jobDescText) {
        AnalysisRequest request = new AnalysisRequest(resumeText, jobDescText);

        try {
            AnalysisResponse response = restTemplate.postForObject(
                "http://nlp-service:8000/api/v1/analyze",
                request,
                AnalysisResponse.class
            );
            return response;
        } catch (HttpClientErrorException | HttpServerErrorException e) {
            logger.error("NLP service error: {}", e.getMessage());
            throw new ResumeAnalysisException("Failed to analyze resume", e);
        }
    }

    public KeywordExtractionResponse extractKeywords(String text) {
        KeywordExtractionRequest request = new KeywordExtractionRequest(text);
        return restTemplate.postForObject(
            "http://nlp-service:8000/api/v1/extract-keywords",
            request,
            KeywordExtractionResponse.class
        );
    }
}
```

---

## Rate Limiting

Currently, no rate limiting is implemented. For production, implement:
- Per-IP rate limiting
- Per-API-key rate limiting
- Exponential backoff for retries

Recommended limits:
- `/analyze`: 10 requests/minute
- `/extract-keywords`: 50 requests/minute
- `/semantic-similarity`: 100 requests/minute

---

## Timeout Guidelines

- Analysis: 5-10 seconds (depends on text length)
- Keyword extraction: 1-2 seconds
- Semantic similarity: 2-5 seconds

Recommended HTTP timeout: 30 seconds

---

## Error Handling Best Practices

```python
# Python example with error handling
import requests
from requests.exceptions import ConnectionError, Timeout

def analyze_with_retry(resume_text, job_desc_text, max_retries=3):
    url = "http://nlp-service:8000/api/v1/analyze"

    for attempt in range(max_retries):
        try:
            response = requests.post(
                url,
                json={
                    "resume_text": resume_text,
                    "job_description_text": job_desc_text
                },
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except Timeout:
            if attempt == max_retries - 1:
                raise
            wait_time = 2 ** attempt  # Exponential backoff
            time.sleep(wait_time)
        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {e}")
            raise
```

---

## Performance Tips

1. **Reuse HTTP connections** with connection pooling
2. **Batch requests** when possible
3. **Cache results** for identical inputs
4. **Monitor response times** to identify bottlenecks
5. **Use async clients** for concurrent requests

---

## Monitoring and Observability

Metrics to monitor:
- Response time (latency) by endpoint
- Error rate (4xx, 5xx responses)
- Model initialization time
- Request volume
- Memory usage

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2024-01-15 | Initial release with 4 endpoints |

---

## Support

For API issues, check:
1. Service health: `GET /api/v1/health`
2. Input validation (review error messages)
3. Service logs
4. Network connectivity

For feature requests or bugs, refer to project issue tracker.
