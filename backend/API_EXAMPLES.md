# Resume Gap Analyzer API Examples

## Overview

This document provides detailed examples for all available API endpoints of the Resume Gap Analyzer backend service.

## Base URL

- **Local Development**: `http://localhost:8080`
- **Docker**: `http://localhost:8080`
- **Production**: `https://api.example.com` (example)

## Authentication

Currently, the API does not require authentication. CORS is configured for development purposes.

---

## 1. Health Check

Check the health status of the service and confirm it's running.

### Request
```http
GET /api/health HTTP/1.1
Host: localhost:8080
Accept: application/json
```

### cURL
```bash
curl -X GET http://localhost:8080/api/health
```

### Response (200 OK)
```json
{
  "status": "UP",
  "service": "resume-gap-analyzer",
  "version": "1.0.0"
}
```

---

## 2. Analyze Resume - File Upload

Analyze a resume file against a job description. Supports PDF, DOCX, and TXT formats.

### Request
```http
POST /api/analyze HTTP/1.1
Host: localhost:8080
Content-Type: multipart/form-data; boundary=----Boundary123

------Boundary123
Content-Disposition: form-data; name="resume"; filename="resume.pdf"
Content-Type: application/pdf

[Binary PDF content]
------Boundary123
Content-Disposition: form-data; name="jobDescription"

Senior Software Engineer - We are looking for an experienced Java developer with expertise in Spring Boot, Kubernetes, and AWS. 5+ years of experience required.
------Boundary123--
```

### cURL
```bash
curl -X POST \
  -F "resume=@/path/to/resume.pdf" \
  -F "jobDescription=Senior Software Engineer - We are looking for an experienced Java developer with expertise in Spring Boot, Kubernetes, and AWS. 5+ years of experience required." \
  http://localhost:8080/api/analyze
```

### Response (200 OK)
```json
{
  "overall_match_score": 0.78,
  "skill_gaps": [
    {
      "skill_name": "Kubernetes",
      "gap_type": "missing",
      "confidence": 0.95,
      "recommendation": "Pursue Kubernetes certification (CKA or CKAD) and build projects using container orchestration"
    },
    {
      "skill_name": "AWS",
      "gap_type": "weak",
      "confidence": 0.82,
      "recommendation": "Deepen AWS expertise through hands-on projects with EC2, S3, and Lambda"
    }
  ],
  "missing_keywords": [
    "containerization",
    "DevOps",
    "infrastructure-as-code",
    "terraform"
  ],
  "semantic_matches": [
    {
      "resume_term": "Java",
      "jd_term": "Java developer",
      "similarity_score": 0.98,
      "explanation": "Direct match with strong semantic similarity"
    },
    {
      "resume_term": "Spring Framework",
      "jd_term": "Spring Boot",
      "similarity_score": 0.87,
      "explanation": "Related but not exact - Spring Framework is broader than Spring Boot"
    }
  ],
  "ats_score": 0.82,
  "action_plan": [
    {
      "priority": "high",
      "category": "skills",
      "action": "Learn Kubernetes",
      "details": "Critical for this role. Focus on container orchestration concepts and hands-on experience with kubectl"
    },
    {
      "priority": "high",
      "category": "experience",
      "action": "Highlight DevOps experience",
      "details": "Add any DevOps, CI/CD, or deployment automation experience to your resume"
    },
    {
      "priority": "medium",
      "category": "skills",
      "action": "Enhance AWS knowledge",
      "details": "Complete AWS Solutions Architect Associate certification and add AWS project examples"
    },
    {
      "priority": "medium",
      "category": "keywords",
      "action": "Include industry keywords",
      "details": "Add terms like 'containerization', 'infrastructure-as-code', and 'terraform' where relevant"
    }
  ],
  "resume_keywords": [
    "Java",
    "Spring Boot",
    "Spring Framework",
    "REST API",
    "Microservices",
    "AWS",
    "Docker",
    "PostgreSQL",
    "MySQL"
  ],
  "jd_keywords": [
    "Java",
    "Spring Boot",
    "Kubernetes",
    "AWS",
    "DevOps",
    "Docker",
    "Terraform",
    "CI/CD",
    "Microservices",
    "REST API"
  ]
}
```

### Error Responses

#### Invalid File Type (400 Bad Request)
```json
{
  "timestamp": "2024-03-26T10:30:00",
  "status": 400,
  "error": "Resume Parsing Error",
  "message": "Unsupported file type. Only PDF, DOCX, and TXT files are supported."
}
```

#### File Too Large (413 Payload Too Large)
```json
{
  "timestamp": "2024-03-26T10:30:00",
  "status": 413,
  "error": "File size exceeds maximum limit of 10MB"
}
```

#### NLP Service Unavailable (503 Service Unavailable)
```json
{
  "timestamp": "2024-03-26T10:30:00",
  "status": 503,
  "error": "NLP Service Error",
  "message": "Failed to connect to NLP service: Connection refused"
}
```

---

## 3. Analyze Resume - Text Input

Analyze resume text provided directly in the request body.

### Request
```http
POST /api/analyze/text HTTP/1.1
Host: localhost:8080
Content-Type: application/json

{
  "resumeText": "John Doe\nSoftware Engineer\nExperience: 6 years\n\nSkills:\n- Java\n- Spring Boot\n- REST API\n- Docker\n- PostgreSQL\n- AWS (EC2, S3)\n\nExperience:\n- 6 years as Backend Engineer\n- Built microservices using Spring Boot\n- Deployed applications using Docker\n- AWS infrastructure management",
  "jobDescription": "Senior Software Engineer - We are looking for an experienced Java developer with expertise in Spring Boot, Kubernetes, and AWS. 5+ years of experience required. Must have DevOps and containerization knowledge."
}
```

### cURL
```bash
curl -X POST http://localhost:8080/api/analyze/text \
  -H "Content-Type: application/json" \
  -d '{
    "resumeText": "John Doe\nSoftware Engineer\nExperience: 6 years\n\nSkills:\n- Java\n- Spring Boot",
    "jobDescription": "Senior Software Engineer position..."
  }'
```

### Python Request
```python
import requests
import json

url = "http://localhost:8080/api/analyze/text"
headers = {"Content-Type": "application/json"}
payload = {
    "resumeText": "John Doe\nSoftware Engineer\n...",
    "jobDescription": "Senior Software Engineer..."
}

response = requests.post(url, json=payload, headers=headers)
result = response.json()
print(json.dumps(result, indent=2))
```

### JavaScript/Node.js Request
```javascript
const axios = require('axios');

const url = 'http://localhost:8080/api/analyze/text';
const data = {
  resumeText: 'John Doe\nSoftware Engineer\n...',
  jobDescription: 'Senior Software Engineer...'
};

axios.post(url, data, {
  headers: { 'Content-Type': 'application/json' }
})
.then(response => {
  console.log(JSON.stringify(response.data, null, 2));
})
.catch(error => {
  console.error('Error:', error.response.data);
});
```

### Response (200 OK)
Same as the file upload response above.

### Error Responses

#### Missing Job Description (400 Bad Request)
```json
{
  "timestamp": "2024-03-26T10:30:00",
  "status": 400,
  "error": "Validation Failed",
  "errors": {
    "jobDescription": "Job description is required"
  }
}
```

#### Resume Text Too Short (400 Bad Request)
```json
{
  "timestamp": "2024-03-26T10:30:00",
  "status": 400,
  "error": "Invalid Argument",
  "message": "Resume text is too short. Minimum 50 characters required."
}
```

---

## 4. Response Field Descriptions

### Top-Level Fields

| Field | Type | Description |
|-------|------|-------------|
| `overall_match_score` | number (0-1) | Overall matching score between resume and JD |
| `skill_gaps` | array | List of identified skill gaps |
| `missing_keywords` | array | Keywords from JD not found in resume |
| `semantic_matches` | array | Semantically similar terms between resume and JD |
| `ats_score` | number (0-1) | ATS (Applicant Tracking System) compatibility score |
| `action_plan` | array | Actionable recommendations for improvement |
| `resume_keywords` | array | Keywords extracted from resume |
| `jd_keywords` | array | Keywords extracted from job description |

### SkillGapDTO Fields

| Field | Type | Description |
|-------|------|-------------|
| `skill_name` | string | Name of the skill |
| `gap_type` | string | Type of gap: "missing", "weak", or "partial" |
| `confidence` | number (0-1) | Confidence level of the assessment |
| `recommendation` | string | Recommendation for addressing the gap |

### SemanticMatchDTO Fields

| Field | Type | Description |
|-------|------|-------------|
| `resume_term` | string | Term found in resume |
| `jd_term` | string | Corresponding term in job description |
| `similarity_score` | number (0-1) | Semantic similarity score |
| `explanation` | string | Explanation of the match |

### ActionItemDTO Fields

| Field | Type | Description |
|-------|------|-------------|
| `priority` | string | Priority level: "high", "medium", or "low" |
| `category` | string | Category: "skills", "experience", "keywords", or "formatting" |
| `action` | string | Action to take |
| `details` | string | Detailed explanation |

---

## 5. Testing the API

### Using Postman

1. Create a new POST request
2. Set URL to: `http://localhost:8080/api/analyze/text`
3. Set header: `Content-Type: application/json`
4. Set body (raw JSON):
```json
{
  "resumeText": "...",
  "jobDescription": "..."
}
```
5. Click Send

### Using VS Code REST Client

Create a file `test.http`:
```http
@host = http://localhost:8080

### Health Check
GET {{host}}/api/health

### Analyze Text
POST {{host}}/api/analyze/text
Content-Type: application/json

{
  "resumeText": "John Doe Software Engineer with 6 years of experience in Java and Spring Boot",
  "jobDescription": "Senior Software Engineer position requiring Java, Spring Boot, Kubernetes, and AWS"
}
```

---

## 6. Score Interpretation

### Overall Match Score
- **0.8 - 1.0**: Excellent fit - Strong alignment with job requirements
- **0.6 - 0.79**: Good fit - Covers most requirements, minor gaps
- **0.4 - 0.59**: Moderate fit - Significant gaps, some alignment
- **0.0 - 0.39**: Poor fit - Major misalignment

### ATS Score
- **0.85 - 1.0**: Will likely pass ATS screening
- **0.70 - 0.84**: Likely to pass, minor keyword optimization possible
- **0.50 - 0.69**: May pass depending on ATS configuration
- **0.0 - 0.49**: Likely to be filtered out by ATS

### Confidence Score
- **0.9 - 1.0**: Very confident assessment
- **0.70 - 0.89**: Confident assessment
- **0.50 - 0.69**: Moderate confidence
- **Below 0.50**: Low confidence, human review recommended

---

## 7. Rate Limiting and Quotas

Currently, the API has no rate limiting. In production, implement:
- Rate limiting per IP
- Quota per user/API key
- Request queuing for high load

---

## 8. Performance Notes

- Average response time: 2-5 seconds (depends on NLP service)
- Maximum file size: 10MB
- Recommended resume length: 200-2000 words
- Maximum concurrent requests: Limited by server resources

---

## 9. Troubleshooting

### Connection Issues
```bash
# Test connectivity to API
curl -X GET http://localhost:8080/api/health

# Check API is running
netstat -tuln | grep 8080
```

### NLP Service Issues
The API will return 503 if NLP service is unavailable. Ensure:
- NLP service is running on the configured URL
- Network connectivity between services
- Firewall rules allow communication

### File Parsing Issues
- Ensure files are not corrupted
- Check file format is supported (PDF, DOCX, TXT)
- For PDFs: Ensure text is selectable (not an image scan)

---

## 10. API Documentation

Access interactive API documentation at:
```
http://localhost:8080/swagger-ui.html
```

Raw OpenAPI specification:
```
http://localhost:8080/v3/api-docs
```
