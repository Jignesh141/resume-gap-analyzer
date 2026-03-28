"""
FastAPI application for Resume-to-Job-Description Gap Analyzer.
Provides REST endpoints for resume analysis, keyword extraction, and semantic similarity.
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .nlp_engine import NLPEngine
from .routes import router, set_nlp_engine

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Global NLP engine
nlp_engine = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for FastAPI app.
    Handles startup (model loading) and shutdown.
    """
    # Startup
    logger.info("Starting NLP microservice...")
    try:
        global nlp_engine
        nlp_engine = NLPEngine(model_name="all-MiniLM-L6-v2")
        nlp_engine.load_model()
        set_nlp_engine(nlp_engine)
        logger.info("NLP engine initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize NLP engine: {e}", exc_info=True)
        raise

    yield

    # Shutdown
    logger.info("Shutting down NLP microservice...")
    if nlp_engine is not None and nlp_engine.model is not None:
        del nlp_engine.model
        logger.info("Model unloaded")


# Create FastAPI app
app = FastAPI(
    title="Resume-to-Job-Description Gap Analyzer",
    description="NLP microservice for analyzing gaps between resumes and job descriptions",
    version="1.0.0",
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to specific domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "service": "Resume-to-Job-Description Gap Analyzer",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "health": "/api/v1/health",
            "analyze": "/api/v1/analyze",
            "extract_keywords": "/api/v1/extract-keywords",
            "semantic_similarity": "/api/v1/semantic-similarity",
        },
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info",
    )
