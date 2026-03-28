# Project Structure - Resume Gap Analyzer Backend

Complete overview of the Spring Boot backend project structure and file descriptions.

## Directory Tree

```
resume-gap-analyzer/backend/
│
├── 📄 pom.xml                              # Maven project configuration
├── 📄 Dockerfile                           # Multi-stage Docker build
├── 📄 docker-compose.yml                   # Docker Compose orchestration
├── 📄 .gitignore                           # Git ignore patterns
├── 📄 .dockerignore                        # Docker ignore patterns
│
├── 📚 Documentation Files
│   ├── README.md                           # Main documentation
│   ├── API_EXAMPLES.md                     # API usage examples
│   ├── DEPLOYMENT.md                       # Deployment guide
│   └── PROJECT_STRUCTURE.md                # This file
│
├── 🚀 Scripts
│   ├── build.sh                            # Build script
│   └── run-local.sh                        # Local run script
│
└── 📁 src/
    │
    ├── 📁 main/
    │   │
    │   ├── 📁 java/com/resumeanalyzer/
    │   │   │
    │   │   ├── 📄 ResumeAnalyzerApplication.java
    │   │   │   └── Entry point of the Spring Boot application
    │   │   │
    │   │   ├── 📁 config/
    │   │   │   ├── 📄 WebConfig.java
    │   │   │   │   └── CORS configuration for frontend integration
    │   │   │   └── 📄 WebClientConfig.java
    │   │   │       └── WebClient bean and NLP service configuration
    │   │   │
    │   │   ├── 📁 controller/
    │   │   │   └── 📄 AnalysisController.java
    │   │   │       ├── POST /api/analyze          - Multipart file upload
    │   │   │       ├── POST /api/analyze/text     - Text input analysis
    │   │   │       └── GET /api/health            - Health check
    │   │   │
    │   │   ├── 📁 service/
    │   │   │   ├── 📄 AnalysisService.java
    │   │   │   │   └── Orchestration service coordinating parsing and NLP
    │   │   │   ├── 📄 ResumeParserService.java
    │   │   │   │   ├── PDF parsing (Apache PDFBox)
    │   │   │   │   ├── DOCX parsing (Apache POI)
    │   │   │   │   └── Text file parsing
    │   │   │   └── 📄 NlpService.java
    │   │   │       ├── WebClient integration for NLP service
    │   │   │       ├── Retry logic with exponential backoff
    │   │   │       └── Timeout and error handling
    │   │   │
    │   │   ├── 📁 dto/
    │   │   │   ├── 📄 AnalysisRequest.java
    │   │   │   │   └── Request payload: resumeText, jobDescription
    │   │   │   ├── 📄 AnalysisResponse.java
    │   │   │   │   └── Complete analysis result
    │   │   │   ├── 📄 SkillGapDTO.java
    │   │   │   │   └── Individual skill gap details
    │   │   │   ├── 📄 SemanticMatchDTO.java
    │   │   │   │   └── Semantic term matching
    │   │   │   ├── 📄 ActionItemDTO.java
    │   │   │   │   └── Actionable recommendations
    │   │   │   ├── 📄 NlpAnalysisRequest.java
    │   │   │   │   └── Request sent to NLP service
    │   │   │   └── 📄 NlpAnalysisResponse.java
    │   │   │       └── Response received from NLP service
    │   │   │
    │   │   └── 📁 exception/
    │   │       ├── 📄 GlobalExceptionHandler.java
    │   │       │   └── Centralized error handling and responses
    │   │       ├── 📄 ResumeParsingException.java
    │   │       │   └── File parsing errors
    │   │       └── 📄 NlpServiceException.java
    │   │           └── NLP service communication errors
    │   │
    │   └── 📁 resources/
    │       ├── 📄 application.yml
    │       │   └── Default configuration
    │       ├── 📄 application-dev.yml
    │       │   └── Development profile
    │       ├── 📄 application-prod.yml
    │       │   └── Production profile
    │       └── 📄 application-docker.yml
    │           └── Docker/Container profile
    │
    └── 📁 test/
        └── 📁 java/com/resumeanalyzer/
            │
            ├── 📄 ResumeAnalyzerApplicationTests.java
            │   └── Application context loading tests
            │
            ├── 📁 service/
            │   └── 📄 ResumeParserServiceTests.java
            │       ├── Text file parsing tests
            │       ├── Empty file validation tests
            │       ├── Unsupported format tests
            │       └── Resume text validation tests
            │
            └── 📁 controller/
                └── 📄 AnalysisControllerTests.java
                    ├── Health check endpoint tests
                    ├── File upload tests
                    ├── Text analysis tests
                    └── Validation error tests
```

## File Descriptions

### Root Configuration Files

| File | Purpose |
|------|---------|
| `pom.xml` | Maven POM with all dependencies (Spring Boot 3.2.3, PDFBox 3.0, POI 5.2.5) |
| `Dockerfile` | Multi-stage build: Maven compile + JRE 17 runtime |
| `docker-compose.yml` | Orchestrates backend + NLP service with health checks |
| `.gitignore` | Maven, IDE, and build artifacts |
| `.dockerignore` | Excludes source code from Docker context |

### Documentation Files

| File | Content |
|------|---------|
| `README.md` | Full project documentation, setup, API overview |
| `API_EXAMPLES.md` | Detailed API endpoint examples with cURL, Python, JavaScript |
| `DEPLOYMENT.md` | Deployment strategies: Docker, K8s, AWS, monitoring |
| `PROJECT_STRUCTURE.md` | This file - complete project structure overview |

### Scripts

| Script | Purpose |
|--------|---------|
| `build.sh` | Builds project, runs tests, creates JAR |
| `run-local.sh` | Starts application in development mode |

### Source Code Organization

#### Main Application (`src/main/java`)

**ResumeAnalyzerApplication.java**
- Spring Boot entry point
- Minimal configuration (main class)

**Config Package**
- `WebConfig.java` - CORS setup for localhost:5173 (Vite frontend)
- `WebClientConfig.java` - WebClient bean, NLP service properties

**Controller Package**
- `AnalysisController.java` - REST endpoints (3 endpoints total)
  - POST /api/analyze
  - POST /api/analyze/text
  - GET /api/health

**Service Package** (Business Logic)
- `AnalysisService.java` - Orchestration layer
  - Coordinates file parsing and NLP analysis
  - Handles input validation

- `ResumeParserService.java` - Resume extraction
  - PDF: PDFBox text extraction
  - DOCX: Apache POI paragraph extraction
  - TXT: UTF-8 text decoding
  - Validates file types and content

- `NlpService.java` - NLP integration
  - WebClient for HTTP communication
  - Retry logic (3 attempts, exponential backoff)
  - 30-second timeout
  - Error handling and status checking

**DTO Package** (Data Transfer Objects)
- `AnalysisRequest` - Client request format
- `AnalysisResponse` - Complete analysis output
- `SkillGapDTO` - Individual skill gaps
- `SemanticMatchDTO` - Term similarity matches
- `ActionItemDTO` - Recommendations
- `NlpAnalysisRequest/Response` - NLP service communication

**Exception Package**
- `GlobalExceptionHandler.java` - Centralized error handling
  - Validation errors (400)
  - File size errors (413)
  - Service errors (503)
  - Generic exceptions (500)

- `ResumeParsingException.java` - Parsing-specific errors
- `NlpServiceException.java` - Service communication errors

#### Resources (`src/main/resources`)

**Configuration Files**
- `application.yml` - Base configuration (port 8080, 10MB upload limit)
- `application-dev.yml` - Development (localhost:8000 NLP, DEBUG logging)
- `application-prod.yml` - Production (strict timeouts, WARN logging)
- `application-docker.yml` - Container environment (nlp-service:8000)

### Test Suite (`src/test/java`)

| Test Class | Coverage |
|-----------|----------|
| `ResumeAnalyzerApplicationTests` | Context loading |
| `ResumeParserServiceTests` | Resume parsing (all formats), validation |
| `AnalysisControllerTests` | REST endpoints, error handling |

## Dependency Structure

```
Spring Boot 3.2.3 (Parent)
├── spring-boot-starter-web
├── spring-boot-starter-validation (Jakarta Bean Validation)
├── spring-boot-starter-webflux (Reactive HTTP client)
├── pdfbox 3.0.0 (PDF text extraction)
├── poi 5.2.5 (DOCX text extraction)
├── poi-ooxml 5.2.5 (DOCX support)
├── lombok (Boilerplate reduction)
├── jackson-databind (JSON serialization)
└── springdoc-openapi 2.3.0 (Swagger UI)
```

## API Endpoint Summary

### 1. Health Check
```
GET /api/health
Status: 200
Response: { status, service, version }
```

### 2. Analyze with File
```
POST /api/analyze
Content-Type: multipart/form-data
Parameters: resume (file), resumeText, jobDescription (required)
Status: 200 / 400 / 413 / 503
Response: AnalysisResponse
```

### 3. Analyze with Text
```
POST /api/analyze/text
Content-Type: application/json
Body: { resumeText, jobDescription }
Status: 200 / 400 / 503
Response: AnalysisResponse
```

## Configuration Properties

### Server
- `server.port` - Default: 8080
- `server.compression.enabled` - Enabled for payloads > 1KB

### File Upload
- `spring.servlet.multipart.max-file-size` - Default: 10MB
- `spring.servlet.multipart.max-request-size` - Default: 10MB

### NLP Service
- `nlp.service.url` - NLP service base URL
- `nlp.service.timeout-seconds` - Request timeout
- `nlp.service.retry-attempts` - Retry count
- `nlp.service.retry-delay-ms` - Retry delay

### CORS
- Allowed origins: localhost:5173, localhost:3000
- Allowed methods: GET, POST, PUT, DELETE, OPTIONS
- Credentials: Enabled

## Error Response Format

All errors follow a consistent structure:
```json
{
  "timestamp": "ISO 8601 datetime",
  "status": "HTTP status code",
  "error": "Error category",
  "message": "Detailed message",
  "errors": { "field": "validation errors" }  // For validation errors
}
```

## Performance Characteristics

| Metric | Value |
|--------|-------|
| Max file size | 10 MB |
| Request timeout | 30 seconds |
| Retry attempts | 3 with backoff |
| JVM memory (dev) | 256-512 MB |
| JVM memory (prod) | 512-1024 MB |
| Concurrent connections | Per server limits |

## Security Measures

- File type validation (MIME type + extension)
- Input validation (non-null, minimum length)
- No sensitive data in error messages
- CORS configured for localhost only
- Proper exception handling (no stack traces in production)

## Development Workflow

1. **Development** - Use `application-dev.yml`, local NLP service
2. **Build** - Run `build.sh` or `mvn clean package`
3. **Container** - Build with `docker build` or `docker-compose up`
4. **Deployment** - Use `docker-compose.yml` or Kubernetes manifests

## Key Design Patterns

1. **Layered Architecture**
   - Controller → Service → DTO/Entity
   - Clear separation of concerns

2. **Dependency Injection**
   - Spring autowiring for services
   - Lombok for boilerplate reduction

3. **Error Handling**
   - Global exception handler
   - Custom exceptions for specific errors

4. **Reactive HTTP Client**
   - WebFlux/Reactor for async NLP calls
   - Retry logic with exponential backoff

5. **Configuration Management**
   - Profile-based configurations
   - Environment variable overrides

## Testing Strategy

- Unit tests for services
- Integration tests for controllers
- Mock NLP service responses
- Test all error scenarios

## Extensibility Points

1. Add authentication (Spring Security)
2. Add database (Spring Data JPA)
3. Add caching (Spring Cache)
4. Add metrics (Micrometer)
5. Add message queuing (Spring AMQP)

## Build Artifacts

- **JAR**: `target/resume-gap-analyzer-1.0.0.jar`
- **Docker Image**: `resume-gap-analyzer:1.0.0`
- **Test Results**: `target/surefire-reports/`
- **Coverage Report**: `target/site/jacoco/`
