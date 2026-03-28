# Quick Start Guide - Resume Gap Analyzer Backend

Get up and running in 5 minutes!

## Prerequisites

- Java 17 JDK installed
- Maven 3.9.0+ installed
- Git (optional)

## Option 1: Run Locally (Fastest)

### 1. Build the Project
```bash
cd backend
mvn clean install
```

### 2. Start the Application
```bash
./run-local.sh
# or
mvn spring-boot:run -Dspring-boot.run.arguments="--spring.profiles.active=dev"
```

### 3. Test the API
```bash
# Health check
curl http://localhost:8080/api/health

# Analyze with text
curl -X POST http://localhost:8080/api/analyze/text \
  -H "Content-Type: application/json" \
  -d '{
    "resumeText": "John Doe, Senior Software Engineer with 6 years of Java experience, Spring Boot, REST APIs, AWS, Docker, PostgreSQL",
    "jobDescription": "Senior Java Engineer needed. Required: Java, Spring Boot, Kubernetes, AWS, Docker, DevOps experience"
  }'
```

### 4. View Swagger UI
Open browser: http://localhost:8080/swagger-ui.html

---

## Option 2: Run with Docker Compose (Recommended for Full Setup)

### 1. Prerequisites
- Docker installed
- Docker Compose installed

### 2. Start Services
```bash
# From backend directory
docker-compose up --build
```

This starts:
- Backend on http://localhost:8080
- NLP Service on http://localhost:8000

### 3. Test the API
```bash
curl http://localhost:8080/api/health
```

### 4. View Logs
```bash
docker-compose logs -f backend
```

### 5. Stop Services
```bash
docker-compose down
```

---

## Project Structure Overview

```
backend/
├── pom.xml                    # Maven configuration
├── Dockerfile                 # Container build
├── docker-compose.yml         # Local orchestration
├── README.md                  # Full documentation
├── API_EXAMPLES.md           # API usage examples
├── DEPLOYMENT.md             # Production deployment
│
├── src/main/java/com/resumeanalyzer/
│   ├── ResumeAnalyzerApplication.java        # Entry point
│   ├── config/               # Configuration classes
│   ├── controller/           # REST endpoints
│   ├── service/              # Business logic
│   ├── dto/                  # Data objects
│   └── exception/            # Error handling
│
├── src/main/resources/
│   ├── application.yml       # Default config
│   ├── application-dev.yml   # Development profile
│   ├── application-prod.yml  # Production profile
│   └── application-docker.yml # Container profile
│
└── src/test/                 # Unit tests
```

---

## API Quick Reference

### Health Check
```bash
GET /api/health
```

### Analyze Resume (File Upload)
```bash
curl -X POST http://localhost:8080/api/analyze \
  -F "resume=@/path/to/resume.pdf" \
  -F "jobDescription=Your job description text"
```

Supported formats: PDF, DOCX, TXT

### Analyze Resume (Text)
```bash
curl -X POST http://localhost:8080/api/analyze/text \
  -H "Content-Type: application/json" \
  -d '{
    "resumeText": "Your resume text",
    "jobDescription": "Your job description"
  }'
```

---

## Response Format

```json
{
  "overall_match_score": 0.78,
  "ats_score": 0.82,
  "skill_gaps": [
    {
      "skill_name": "Kubernetes",
      "gap_type": "missing",
      "confidence": 0.95,
      "recommendation": "Learn Kubernetes"
    }
  ],
  "missing_keywords": ["DevOps", "infrastructure"],
  "action_plan": [
    {
      "priority": "high",
      "category": "skills",
      "action": "Learn Kubernetes",
      "details": "Critical for this role"
    }
  ],
  "resume_keywords": ["Java", "Spring Boot"],
  "jd_keywords": ["Java", "Kubernetes", "AWS"]
}
```

---

## Common Tasks

### Run Tests
```bash
mvn test
```

### Build JAR Only
```bash
mvn clean package -DskipTests
java -jar target/resume-gap-analyzer-1.0.0.jar
```

### Build Docker Image
```bash
docker build -t resume-gap-analyzer:1.0.0 .
docker run -p 8080:8080 resume-gap-analyzer:1.0.0
```

### Check Logs
```bash
# Local
tail -f logs/resume-analyzer.log

# Docker
docker logs -f resume-gap-analyzer-backend
```

### View API Documentation
- Swagger UI: http://localhost:8080/swagger-ui.html
- OpenAPI JSON: http://localhost:8080/v3/api-docs

---

## Configuration

### Change NLP Service URL
```bash
# Local development
export NLP_SERVICE_URL=http://localhost:8000

# Docker deployment
docker run -e NLP_SERVICE_URL=http://nlp-service:8000 ...
```

### Change Server Port
```bash
# Local
mvn spring-boot:run -Dspring-boot.run.arguments="--server.port=9090"

# Docker
docker run -p 9090:8080 -e SERVER_PORT=9090 ...
```

### Change Log Level
```bash
export LOGGING_LEVEL_COM_RESUMEANALYZER=DEBUG
```

---

## Troubleshooting

### Cannot connect to NLP service
- Ensure NLP service is running on configured URL
- Check `NLP_SERVICE_URL` environment variable
- Verify network connectivity

### File upload fails
- Check file is not corrupted
- Ensure file is under 10MB
- Check supported format (PDF, DOCX, TXT)

### Port already in use
```bash
# Change port
mvn spring-boot:run -Dspring-boot.run.arguments="--server.port=8081"

# Or kill process on port 8080
lsof -i :8080
kill -9 <PID>
```

### Out of memory
- Increase JVM memory: `export JAVA_OPTS="-Xmx1024m"`

---

## Next Steps

1. **Explore API** - Try different resume and job description combinations
2. **Read Documentation** - See `README.md` and `API_EXAMPLES.md`
3. **Deploy to Docker** - Use `docker-compose up` for production-like setup
4. **Integrate Frontend** - Connect React frontend from localhost:5173
5. **Review Code** - Check service implementations in `src/main/java`

---

## File Descriptions

| File | Purpose |
|------|---------|
| `pom.xml` | Maven dependencies and build config |
| `Dockerfile` | Container build (Maven + Java 17 JRE) |
| `docker-compose.yml` | Orchestrate backend + NLP service |
| `application.yml` | Spring Boot configuration |
| `application-dev.yml` | Development settings (debug logging) |
| `application-prod.yml` | Production settings (warn logging) |
| `ResumeAnalyzerApplication.java` | Main entry point |
| `AnalysisController.java` | REST endpoints |
| `AnalysisService.java` | Business logic |
| `ResumeParserService.java` | PDF/DOCX/TXT parsing |
| `NlpService.java` | NLP service integration |

---

## Technology Stack

- **Java**: 17
- **Spring Boot**: 3.2.3
- **Build Tool**: Maven
- **PDF**: Apache PDFBox 3.0
- **DOCX**: Apache POI 5.2.5
- **HTTP Client**: Spring WebFlux
- **API Docs**: SpringDoc OpenAPI (Swagger)
- **JSON**: Jackson
- **Container**: Docker + Docker Compose

---

## Key Features

- ✅ Upload PDF, DOCX, or TXT resumes
- ✅ Analyze against job descriptions
- ✅ Extract and match skills
- ✅ Calculate match scores
- ✅ Provide actionable recommendations
- ✅ REST API with Swagger documentation
- ✅ CORS enabled for frontend integration
- ✅ Production-ready error handling
- ✅ Docker containerization
- ✅ Comprehensive test suite

---

## Support & Documentation

- **Full README**: See `README.md`
- **API Examples**: See `API_EXAMPLES.md`
- **Deployment**: See `DEPLOYMENT.md`
- **Project Structure**: See `PROJECT_STRUCTURE.md`
- **Swagger UI**: http://localhost:8080/swagger-ui.html

---

## Performance Tips

1. Use Docker Compose for NLP service reliability
2. Ensure NLP service is responsive (check health endpoint)
3. Provide resumes of 200-2000 words for best results
4. Monitor logs for performance issues
5. Scale horizontally with load balancer if needed

---

## Security Notes

- CORS configured for localhost development
- File uploads limited to 10MB
- Input validation on all endpoints
- Sensitive errors hidden in production
- No authentication currently (add as needed)

---

Good luck! Feel free to explore the API and integrate with your frontend.
