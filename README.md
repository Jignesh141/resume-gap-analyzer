# Resume Gap Analyzer

> Paste your resume and a job description — get a detailed breakdown of skill gaps, missing ATS keywords, semantic matches, and a prioritized action plan to maximize your chances of getting the interview.

![Resume Gap Analyzer](https://img.shields.io/badge/version-1.0.0-blue)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.2-brightgreen)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688)
![React](https://img.shields.io/badge/React-18-61DAFB)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)

---

## What It Does

Most job seekers don't know why their resumes get filtered out. Applicant Tracking Systems (ATS) reject ~75% of resumes before a human ever sees them — usually because of missing keywords or poor formatting, not lack of qualifications.

This tool bridges that gap. Upload or paste your resume, paste the job description, and get:

- **Overall match score** (0–100) — how well your resume aligns with the role
- **Skill gap analysis** — exact skills the JD requires that your resume lacks
- **ATS keyword check** — keywords the ATS will scan for, flagged as matched or missing
- **Semantic matching** — detects when you say the same thing differently (e.g. *"built microservices"* ≈ *"distributed systems experience"*)
- **Prioritized action plan** — specific, actionable steps: "Add 'Kubernetes' near your Docker experience", not just "improve your resume"
- **ATS compatibility score** — how well-optimized your resume is for automated screening

---

## Architecture

```
┌─────────────────┐     ┌──────────────────────┐     ┌──────────────────────────┐
│  React Frontend │────▶│  Spring Boot Backend  │────▶│  Python NLP Microservice │
│  (Vite + TS)    │     │  (Java 17, Port 8080) │     │  (FastAPI, Port 8000)    │
│  Port 5173/80   │     │  File parsing, API    │     │  sentence-transformers   │
└─────────────────┘     └──────────────────────┘     │  Semantic embeddings     │
                                                      └──────────────────────────┘
```

**Three services, each with a clear responsibility:**

| Service | Tech | Role |
|---|---|---|
| `frontend` | React 18, TypeScript, Vite, Tailwind, Framer Motion, Recharts | UI, file upload, results visualization |
| `backend` | Spring Boot 3.2, Java 17, PDFBox, Apache POI | Resume parsing (PDF/DOCX), orchestration |
| `nlp-service` | FastAPI, sentence-transformers, scikit-learn | Embeddings, semantic similarity, NLP analysis |

---

## Tech Stack

**Frontend**
- React 18 + TypeScript
- Vite (build tool)
- Tailwind CSS (styling)
- Framer Motion (animations)
- Recharts (data visualization)
- Radix UI (accessible components)
- Axios (HTTP client)
- React Dropzone (file upload)

**Backend**
- Java 17 + Spring Boot 3.2
- Apache PDFBox 3.x (PDF parsing)
- Apache POI 5.x (DOCX parsing)
- Spring WebFlux WebClient (async HTTP)
- SpringDoc OpenAPI (Swagger UI)

**NLP Service**
- Python 3.11 + FastAPI
- sentence-transformers (`all-MiniLM-L6-v2`)
- PyTorch (CPU build)
- scikit-learn (cosine similarity)
- 200+ skill dictionary across 15 categories

**Infrastructure**
- Docker + Docker Compose
- Nginx (frontend static serving + API proxy)
- Amazon Corretto 17 (JRE)

---

## Getting Started

### Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and Docker Compose
- 4GB+ RAM recommended (NLP model loading)

### Run with Docker (recommended)

```bash
git clone https://github.com/Jignesh141/resume-gap-analyzer.git
cd resume-gap-analyzer
docker-compose up --build
```

> **First run:** Docker will download the `all-MiniLM-L6-v2` model (~90MB). This takes 2–3 minutes. Subsequent starts are instant because the model is cached in a Docker volume.

Once running, open **http://localhost:5173**

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8080 |
| Swagger UI | http://localhost:8080/swagger-ui.html |
| NLP Service | http://localhost:8000 |
| NLP Health | http://localhost:8000/api/v1/health |

### Run Locally (without Docker)

**Requirements:** Python 3.10+, Java 17+, Maven, Node.js 18+

```bash
# Terminal 1 — NLP Service
cd nlp-service
python3 -m venv .venv && source .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Terminal 2 — Backend
cd backend
NLP_SERVICE_URL=http://localhost:8000 SPRING_PROFILES_ACTIVE=dev ./mvnw spring-boot:run

# Terminal 3 — Frontend
cd frontend
npm install && npm run dev
```

---

## How to Use

1. **Upload your resume** — drag & drop a PDF or DOCX file, or paste the text directly
2. **Paste the job description** — copy the full JD from LinkedIn, Indeed, etc.
3. **Click Analyze** — results appear in ~10–30 seconds
4. **Review the tabs:**
   - **Skills** — bar chart of matched, weak, and missing skills
   - **Keywords** — ATS keyword audit with critical missing keywords flagged
   - **Semantic** — terms you use that mean the same thing as JD requirements
   - **Actions** — prioritized checklist of specific resume edits to make
   - **ATS** — ATS compatibility score with issues and recommendations

---

## API Reference

### `POST /api/analyze` — File Upload
```
Content-Type: multipart/form-data

resume: <file>          (PDF, DOCX, or TXT)
jobDescription: <text>  (job description text)
```

### `POST /api/analyze/text` — Text Input
```json
{
  "resumeText": "Full resume text...",
  "jobDescription": "Full job description text..."
}
```

### Response Shape
```json
{
  "overall_match_score": 72.4,
  "ats_score": 68.1,
  "skill_gaps": [
    {
      "skill_name": "Kubernetes",
      "gap_type": "missing",
      "confidence": 0.95,
      "importance": "critical",
      "recommendation": "Add Kubernetes experience near your Docker section."
    }
  ],
  "keyword_matches": ["Python", "REST API", "Docker"],
  "missing_keywords": ["Kubernetes", "Terraform", "CI/CD"],
  "semantic_matches": [
    {
      "resume_term": "built microservices",
      "jd_term": "distributed systems experience",
      "similarity_score": 0.87,
      "explanation": "High semantic similarity — same concept, different wording"
    }
  ],
  "action_plan": [
    {
      "priority": "high",
      "category": "add_keyword",
      "action": "Add 'Kubernetes' to your resume",
      "details": "This keyword appears 4 times in the JD and is missing from your resume.",
      "estimated_impact": "high"
    }
  ]
}
```

---

## Project Structure

```
resume-gap-analyzer/
├── docker-compose.yml
├── frontend/                   # React + TypeScript SPA
│   ├── src/
│   │   ├── components/
│   │   │   ├── analysis/       # Results components (score, charts, action plan)
│   │   │   ├── upload/         # Resume upload + job description input
│   │   │   ├── layout/         # Header, footer
│   │   │   └── ui/             # Reusable UI components (Button, Card, Badge...)
│   │   ├── lib/
│   │   │   ├── api.ts          # API client + response transformation
│   │   │   └── utils.ts        # Utility functions
│   │   └── types/index.ts      # TypeScript types
│   ├── Dockerfile
│   └── nginx.conf
├── backend/                    # Spring Boot API
│   ├── src/main/java/com/resumeanalyzer/
│   │   ├── controller/         # REST endpoints
│   │   ├── service/            # Business logic (parsing, NLP calls)
│   │   ├── dto/                # Request/response DTOs
│   │   ├── config/             # CORS, WebClient config
│   │   └── exception/          # Error handling
│   ├── src/main/resources/
│   │   ├── application.yml
│   │   ├── application-dev.yml
│   │   └── application-docker.yml
│   └── Dockerfile
└── nlp-service/                # Python FastAPI NLP engine
    ├── app/
    │   ├── main.py             # FastAPI app + model lifecycle
    │   ├── routes.py           # API endpoints
    │   ├── nlp_engine.py       # Core NLP: embeddings, gap analysis, scoring
    │   ├── skills_dictionary.py# 200+ skills across 15 categories with synonyms
    │   └── models.py           # Pydantic request/response models
    ├── requirements.txt
    └── Dockerfile
```

---

## Configuration

### Environment Variables

| Variable | Service | Default | Description |
|---|---|---|---|
| `SPRING_PROFILES_ACTIVE` | backend | `docker` | Spring profile (`dev` or `docker`) |
| `NLP_SERVICE_URL` | backend | `http://nlp-service:8000` | NLP service base URL |
| `MODEL_NAME` | nlp-service | `all-MiniLM-L6-v2` | Sentence transformer model |
| `HF_HOME` | nlp-service | `/home/appuser/.cache/huggingface` | HuggingFace cache directory |

### Changing the NLP Model

Edit `nlp-service/app/main.py` and change the model name:
```python
nlp_engine = NLPEngine(model_name="all-mpnet-base-v2")  # More accurate, slower
```

Any model from [sentence-transformers](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) works.

---

## Troubleshooting

**NLP service takes long to start**
The model downloads on first run (~90MB). Check logs with `docker logs nlp-service`. Wait for `NLP engine initialized successfully`.

**Backend 503 errors**
The backend waits for the NLP service to be healthy before starting. If the NLP service is still loading, wait ~2 minutes and retry.

**Port already in use**
```bash
docker-compose down && docker-compose up
```

**Full reset (clear model cache)**
```bash
docker-compose down -v && docker-compose up --build
```

---

## License

MIT License — see [LICENSE](LICENSE) for details.
