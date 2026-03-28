# Resume-to-Job-Description Gap Analyzer - Backend

A Spring Boot 3.2.x backend service for analyzing gaps between a resume and a job description using NLP processing.

## Features

- **Resume Parsing**: Supports PDF, DOCX, and plain text resume uploads
- **Job Description Analysis**: Accepts job descriptions as text input
- **NLP Integration**: Calls Python NLP microservice for intelligent analysis
- **Gap Analysis**: Identifies missing skills, keywords, and semantic mismatches
- **ATS Score**: Calculates Application Tracking System compatibility score
- **Action Plan**: Generates actionable recommendations for improvement
- **REST API**: Comprehensive OpenAPI/Swagger documentation
- **CORS Enabled**: Pre-configured for frontend integration with Vite/localhost:5173

## Tech Stack

- **Java**: 17
- **Spring Boot**: 3.2.3
- **Build Tool**: Maven
- **PDF Processing**: Apache PDFBox 3.0.0
- **DOCX Processing**: Apache POI 5.2.5
- **HTTP Client**: Spring WebClient with Reactor Netty
- **API Documentation**: SpringDoc OpenAPI (Swagger UI)
- **Database**: N/A (Stateless service)
- **Containerization**: Docker multi-stage build

## Project Structure

```
backend/
├── pom.xml                                    # Maven configuration
├── Dockerfile                                 # Multi-stage Docker build
├── docker-compose.yml                        # Docker Compose for local development
├── README.md                                 # This file
├── .gitignore                               # Git ignore rules
├── .dockerignore                            # Docker ignore rules
│
├── src/main/
│   ├── java/com/resumeanalyzer/
│   │   ├── ResumeAnalyzerApplication.java   # Main entry point
│   │   ├── config/
│   │   │   ├── WebConfig.java              # CORS configuration
│   │   │   └── WebClientConfig.java        # WebClient bean setup
│   │   ├── controller/
│   │   │   └── AnalysisController.java     # REST endpoints
│   │   ├── service/
│   │   │   ├── AnalysisService.java        # Orchestration service
│   │   │   ├── ResumeParserService.java    # Resume parsing logic
│   │   │   └── NlpService.java             # NLP service integration
│   │   ├── dto/
│   │   │   ├── AnalysisRequest.java        # Request DTO
│   │   │   ├── AnalysisResponse.java       # Response DTO
│   │   │   ├── SkillGapDTO.java
│   │   │   ├── SemanticMatchDTO.java
│   │   │   ├── ActionItemDTO.java
│   │   │   ├── NlpAnalysisRequest.java
│   │   │   └── NlpAnalysisResponse.java
│   │   └── exception/
│   │       ├── GlobalExceptionHandler.java # Global error handling
│   │       ├── ResumeParsingException.java
│   │       └── NlpServiceException.java
│   │
│   └── resources/
│       └── application.yml                 # Spring Boot configuration
│
├── src/test/
│   └── java/com/resumeanalyzer/
│       ├── ResumeAnalyzerApplicationTests.java
│       ├── service/
│       │   └── ResumeParserServiceTests.java
│       └── controller/
│           └── AnalysisControllerTests.java
```

## Prerequisites

- Java 17 or later
- Maven 3.9.0 or later
- Docker & Docker Compose (optional, for containerized deployment)
- Python NLP service running at http://localhost:8000 or http://nlp-service:8000

## Installation & Setup

### Local Development

1. **Clone the repository**
   ```bash
   cd backend
   ```

2. **Build the project**
   ```bash
   mvn clean install
   ```

3. **Run the application**
   ```bash
   mvn spring-boot:run
   ```

   The application will start on `http://localhost:8080`

### Using Docker Compose

The project includes a `docker-compose.yml` that orchestrates both the NLP service and backend:

```bash
docker-compose up --build
```

This will:
- Build the Java backend image
- Pull/build the NLP service image
- Start both services on a shared network
- Configure health checks for both services

## Configuration

Configuration is managed through `src/main/resources/application.yml`:

```yaml
server:
  port: 8080

nlp:
  service:
    url: http://nlp-service:8000
    timeout-seconds: 30
    retry-attempts: 3
    retry-delay-ms: 1000

spring:
  servlet:
    multipart:
      max-file-size: 10MB
      max-request-size: 10MB
```

Override any configuration with environment variables:
- `SERVER_PORT` - Server port (default: 8080)
- `NLP_SERVICE_URL` - NLP service URL (default: http://nlp-service:8000)

## API Endpoints

### 1. Health Check
```http
GET /api/health
```
Returns service health status.

**Response:**
```json
{
  "status": "UP",
  "service": "resume-gap-analyzer",
  "version": "1.0.0"
}
```

### 2. Analyze with File Upload
```http
POST /api/analyze
Content-Type: multipart/form-data

Parameters:
- resume (file, optional): Resume file (PDF, DOCX, or TXT)
- resumeText (string, optional): Raw resume text
- jobDescription (string, required): Job description text
```

Either `resume` file or `resumeText` must be provided.

**Example with cURL:**
```bash
curl -X POST \
  -F "resume=@resume.pdf" \
  -F "jobDescription=Looking for Senior Java developer..." \
  http://localhost:8080/api/analyze
```

**Response:**
```json
{
  "overall_match_score": 0.78,
  "skill_gaps": [
    {
      "skill_name": "Kubernetes",
      "gap_type": "missing",
      "confidence": 0.95,
      "recommendation": "Complete Kubernetes certification"
    }
  ],
  "missing_keywords": ["containerization", "DevOps"],
  "semantic_matches": [],
  "ats_score": 0.82,
  "action_plan": [
    {
      "priority": "high",
      "category": "skills",
      "action": "Learn Kubernetes",
      "details": "Essential for this role"
    }
  ],
  "resume_keywords": ["Java", "Spring Boot", "AWS"],
  "jd_keywords": ["Java", "Kubernetes", "AWS", "Docker"]
}
```

### 3. Analyze with Text
```http
POST /api/analyze/text
Content-Type: application/json

{
  "resumeText": "John Doe...",
  "jobDescription": "Looking for..."
}
```

**Response:** Same as above

## Resume Supported Formats

1. **PDF**: Full text extraction using Apache PDFBox 3.0
2. **DOCX**: Full text extraction from paragraphs using Apache POI
3. **TXT**: Plain text files with UTF-8 encoding

## Error Handling

All errors follow a consistent format:

```json
{
  "timestamp": "2024-03-26T10:30:00",
  "status": 400,
  "error": "Validation Failed",
  "message": "Error details here"
}
```

### Common HTTP Status Codes

- `200 OK` - Analysis completed successfully
- `400 Bad Request` - Invalid input parameters
- `413 Payload Too Large` - File exceeds 10MB limit
- `503 Service Unavailable` - NLP service unreachable

## Testing

Run the test suite:

```bash
mvn test
```

Run a specific test:
```bash
mvn test -Dtest=ResumeParserServiceTests
```

Generate test coverage report:
```bash
mvn jacoco:report
```

## Building Docker Image

Build the Docker image manually:

```bash
docker build -t resume-gap-analyzer:1.0.0 .
```

Run the container:
```bash
docker run -p 8080:8080 \
  -e NLP_SERVICE_URL=http://nlp-service:8000 \
  resume-gap-analyzer:1.0.0
```

## API Documentation

Swagger UI is available at: `http://localhost:8080/swagger-ui.html`

OpenAPI JSON: `http://localhost:8080/v3/api-docs`

## Performance Considerations

1. **File Upload Limits**: Maximum 10MB per file
2. **Timeout**: NLP service calls timeout after 30 seconds
3. **Retry Logic**: Failed NLP requests retry up to 3 times with exponential backoff
4. **Memory**: JVM configured with -Xms256m -Xmx512m for Docker containers
5. **Compression**: HTTP response compression enabled for payloads > 1KB

## Security Considerations

1. **File Validation**: File type validation based on MIME type and extension
2. **CORS**: Configured for localhost development
3. **Input Validation**: All inputs validated using Jakarta Bean Validation
4. **Error Messages**: Non-sensitive error messages in production

## Logging

Configure logging via environment variable `SPRING_PROFILES_ACTIVE`:
- `dev`: DEBUG level for `com.resumeanalyzer`
- `prod`: INFO level with file output

## Troubleshooting

### NLP Service Connection Error
```
NLP service error: Failed to connect to NLP service
```
**Solution**: Ensure the NLP service is running and `NLP_SERVICE_URL` is correctly configured.

### File Parsing Error
```
Resume Parsing Error: Failed to parse PDF resume
```
**Solution**: Ensure the PDF file is not corrupted and contains readable text.

### Timeout Error
```
NLP service error: Request timeout after 30 seconds
```
**Solution**: Increase `NLP_SERVICE_TIMEOUT_SECONDS` or optimize the NLP service.

## Contributing

1. Follow Java naming conventions (camelCase for variables, PascalCase for classes)
2. Use Lombok annotations for cleaner code
3. Add tests for new features
4. Update documentation for API changes

## License

Proprietary - All rights reserved

## Support

For issues and questions, contact the development team.
