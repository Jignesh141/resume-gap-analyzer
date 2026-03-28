# Resume-to-Job-Description Gap Analyzer - NLP Microservice

A production-grade FastAPI microservice for analyzing gaps between resumes and job descriptions using advanced NLP techniques.

## Features

- **Semantic Similarity Analysis**: Uses sentence-transformers (all-MiniLM-L6-v2) for understanding contextual meaning
- **Comprehensive Keyword Extraction**: 200+ technical skills across 20+ categories (programming languages, frameworks, databases, cloud platforms, methodologies, etc.)
- **Skill Gap Analysis**: Identifies missing, weak, and semantically related skills
- **ATS Scoring**: Evaluates Applicant Tracking System compatibility
- **Experience Level Detection**: Extracts and analyzes years of experience and leadership indicators
- **Actionable Recommendations**: Generates prioritized action items with concrete guidance
- **Production-Ready**: Full error handling, logging, health checks, and CORS support

## Architecture

The microservice is designed to be called by a Spring Boot backend and consists of:

- **NLP Engine**: Core processing engine with semantic and pattern-based analysis
- **Skills Dictionary**: Comprehensive dictionary with 200+ skills and synonyms
- **API Routes**: Four main endpoints for different analysis needs
- **Models**: Pydantic models for request/response validation

## Installation

### Prerequisites

- Python 3.11+
- pip or conda

### Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Note: First run will download the sentence-transformers model (~80MB)
```

## Running the Service

### Development

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production with Docker

```bash
# Build image
docker build -t resume-gap-analyzer:1.0.0 .

# Run container
docker run -p 8000:8000 resume-gap-analyzer:1.0.0
```

## API Endpoints

### 1. Health Check
```
GET /api/v1/health
```

Returns service status and model initialization state.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "version": "1.0.0"
}
```

### 2. Comprehensive Analysis
```
POST /api/v1/analyze
```

Performs complete gap analysis between resume and job description.

**Request:**
```json
{
  "resume_text": "Full resume text content...",
  "job_description_text": "Full job description text..."
}
```

**Response:**
```json
{
  "overall_match_score": 72.5,
  "skill_gaps": [
    {
      "skill_name": "Kubernetes",
      "gap_type": "missing",
      "confidence": 0.95,
      "recommendation": "Add Kubernetes experience with real project examples",
      "importance": "critical"
    }
  ],
  "keyword_matches": ["Python", "Docker", "AWS", "PostgreSQL"],
  "missing_keywords": ["Kubernetes", "Terraform", "gRPC"],
  "semantic_matches": [
    {
      "resume_term": "Distributed caching",
      "jd_term": "Redis expertise",
      "similarity_score": 0.78,
      "explanation": "Your experience with distributed caching aligns with Redis requirements"
    }
  ],
  "experience_alignment": {
    "resume_years": [3, 5],
    "required_years": [5],
    "leadership_mentioned": true
  },
  "ats_score": 68.5,
  "action_plan": [
    {
      "priority": "high",
      "category": "add_keyword",
      "action": "Add 'Kubernetes' skill to resume",
      "details": "Required skill for this role. Add it to skills section with specific projects.",
      "estimated_impact": "high"
    }
  ]
}
```

### 3. Keyword Extraction
```
POST /api/v1/extract-keywords
```

Extracts technical skills and keywords from text.

**Request:**
```json
{
  "text": "5 years of Python development with Django and PostgreSQL..."
}
```

**Response:**
```json
{
  "keywords": ["Python", "Django", "PostgreSQL"],
  "categories": {
    "programming_languages": ["Python"],
    "web_frameworks": ["Django"],
    "databases": ["PostgreSQL"]
  }
}
```

### 4. Semantic Similarity
```
POST /api/v1/semantic-similarity
```

Compares semantic similarity between two texts.

**Request:**
```json
{
  "text1": "Built microservices architecture with Docker",
  "text2": "Experience with containerized distributed systems"
}
```

**Response:**
```json
{
  "similarity_score": 0.82,
  "explanation": "Texts have significant semantic overlap"
}
```

## Analysis Components

### 1. Overall Match Score (0-100)
Calculated from:
- Direct skill matches (60% weight)
- ATS compatibility score (20% weight)
- Gap severity adjustment (20% weight)

### 2. Skill Gaps
- **Missing**: Skills in JD but not in resume
- **Weak**: Skills present but with low confidence
- **Semantic Match**: Related skills using different terminology

Gap types include importance levels (critical, high, medium, low) and confidence scores.

### 3. ATS Scoring
Evaluates:
- Presence of critical keywords from job description
- Standard section formatting
- Quantified results and metrics
- Technical depth indicators

### 4. Experience Alignment
- Extracts years of experience from both documents
- Detects leadership and management indicators
- Identifies experience level mismatches

### 5. Action Plan
Generates prioritized recommendations:
- **Add Keywords**: Introduce missing critical terms
- **Emphasize**: Highlight matching skills with better context
- **Reword**: Leverage semantic similarities
- **Restructure**: Improve ATS compatibility
- **Remove**: Delete irrelevant content

## Skills Dictionary

The service recognizes 200+ technical skills across 20 categories:

- Programming Languages (20+)
- Web Frameworks (15+)
- Databases (15+)
- Cloud Platforms (8)
- AWS Services (10+)
- Containerization (5)
- DevOps Tools (12+)
- Version Control (6)
- Message Queues (5)
- Data Technologies (10+)
- Machine Learning (12+)
- Testing Frameworks (12+)
- ORMs/Mappers (9)
- Design Patterns (9)
- Methodologies (9)
- Soft Skills (10+)
- APIs/Protocols (10+)
- Security (10+)
- Monitoring/Observability (8)
- Architecture Concepts (9)
- Tools (12+)
- Mobile Development (7)
- Embedded Systems (6)

Each skill includes multiple synonyms and aliases for better matching.

## Implementation Details

### Semantic Similarity
Uses `sentence-transformers/all-MiniLM-L6-v2` model:
- Lightweight (~80MB)
- Fast inference
- Good semantic understanding
- Efficient for real-time processing

### Keyword Extraction
Multi-strategy approach:
1. **Pattern Matching**: Regex patterns for common technologies
2. **Dictionary Lookup**: 200+ skills with aliases
3. **Semantic Enhancement**: Uses embeddings for similarity-based matching

### ATS Scoring
Evaluates:
- Keyword density from job description
- Section structure (Skills, Experience, Education)
- Use of action verbs and metrics
- Technical terminology presence

### Gap Analysis
- Identifies critical missing required skills
- Flags missing preferred skills
- Detects semantic matches using embeddings
- Calculates confidence scores

## Integration with Spring Boot Backend

The microservice is designed for REST API integration:

```java
// Example Spring Boot integration
@RestTemplate
private RestTemplate restTemplate;

public AnalysisResponse analyzeResume(String resumeText, String jobDescText) {
    AnalysisRequest request = new AnalysisRequest(resumeText, jobDescText);
    return restTemplate.postForObject(
        "http://nlp-service:8000/api/v1/analyze",
        request,
        AnalysisResponse.class
    );
}
```

## Performance Considerations

- **Model Loading**: ~5-10 seconds on first startup
- **Analysis Time**: ~2-5 seconds per resume-JD pair (depends on text length)
- **Memory**: ~500MB typical (800MB peak during model loading)
- **Inference**: CPU-optimized for efficient processing

### Optimization Tips

1. **Batch Processing**: Group multiple analyses
2. **Caching**: Cache embeddings for frequently analyzed skills
3. **Text Preprocessing**: Clean and normalize input text
4. **Async Handling**: Use FastAPI's async capabilities for concurrent requests

## Logging and Debugging

Logs are configured at INFO level by default. Set environment variable for debugging:

```bash
export LOG_LEVEL=DEBUG
```

Check container logs:
```bash
docker logs resume-gap-analyzer
```

## Error Handling

The service provides comprehensive error handling:

- **500 Errors**: Model initialization or processing failures
- **400 Errors**: Invalid request format
- **Validation Errors**: Pydantic will return detailed validation messages

Example error response:
```json
{
  "detail": "Analysis failed: Invalid input text"
}
```

## Testing

### Manual Testing with cURL

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Extract keywords
curl -X POST http://localhost:8000/api/v1/extract-keywords \
  -H "Content-Type: application/json" \
  -d '{"text":"5 years Python Django development"}'

# Semantic similarity
curl -X POST http://localhost:8000/api/v1/semantic-similarity \
  -H "Content-Type: application/json" \
  -d '{"text1":"Docker containers","text2":"containerization"}'

# Full analysis
curl -X POST http://localhost:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text":"...",
    "job_description_text":"..."
  }'
```

## Deployment

### Docker Compose Example

```yaml
version: "3.8"
services:
  nlp-service:
    build: .
    ports:
      - "8000:8000"
    environment:
      - LOG_LEVEL=INFO
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/api/v1/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
```

### Kubernetes Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nlp-service
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nlp-service
  template:
    metadata:
      labels:
        app: nlp-service
    spec:
      containers:
      - name: nlp-service
        image: resume-gap-analyzer:1.0.0
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "1Gi"
            cpu: "1000m"
        livenessProbe:
          httpGet:
            path: /api/v1/health
            port: 8000
          initialDelaySeconds: 40
          periodSeconds: 30
```

## Troubleshooting

### Model Download Issues
If the model fails to download, you can pre-download it:
```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')
```

### High Memory Usage
- Reduce batch size for concurrent requests
- Use CPU-only inference if GPU is unavailable
- Monitor with: `docker stats resume-gap-analyzer`

### Slow Analysis
- Check text length (very long texts take longer)
- Verify CPU availability
- Monitor model loading on first startup

## Future Enhancements

- Support for more languages
- Custom skill dictionary per industry
- Caching layer for frequently analyzed documents
- Advanced NER (Named Entity Recognition) for better extraction
- Resume formatting suggestions
- Interview preparation recommendations
- Integration with job boards APIs

## License

This microservice is part of the Resume-to-Job-Description Gap Analyzer system.

## Support

For issues or questions, refer to the main project documentation or contact the development team.
