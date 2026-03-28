"""
Configuration management for the NLP microservice.
Supports environment variables and .env files.
"""

import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env file."""

    # Service Configuration
    service_name: str = "Resume-to-Job-Description Gap Analyzer"
    service_version: str = "1.0.0"
    debug: bool = False

    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000
    workers: int = 4

    # Logging Configuration
    log_level: str = "INFO"

    # Model Configuration
    model_name: str = "all-MiniLM-L6-v2"
    model_cache_dir: str = "/tmp/sentence-transformers"

    # CORS Configuration
    cors_origins: list = ["*"]
    cors_credentials: bool = True
    cors_methods: list = ["*"]
    cors_headers: list = ["*"]

    # Feature Flags
    enable_semantic_matching: bool = True
    enable_ats_scoring: bool = True
    enable_action_plan: bool = True

    # Analysis Parameters
    max_resume_length: int = 50000
    max_jd_length: int = 50000
    semantic_match_threshold: float = 0.65
    min_semantic_match_score: float = 0.65
    max_semantic_matches: int = 20

    # Performance Tuning
    batch_size: int = 32
    num_workers: int = 4
    timeout_seconds: int = 30

    # Gap Analysis Parameters
    critical_skill_threshold: float = 0.95
    high_importance_threshold: float = 0.85
    medium_importance_threshold: float = 0.70

    # ATS Scoring Parameters
    ats_keyword_weight: float = 0.8
    ats_formatting_weight: float = 0.2

    class Config:
        """Pydantic config for settings."""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Create global settings instance
settings = Settings()


def get_settings() -> Settings:
    """Get application settings."""
    return settings


def validate_settings() -> bool:
    """Validate critical settings."""
    if settings.model_name not in ["all-MiniLM-L6-v2"]:
        raise ValueError(f"Unsupported model: {settings.model_name}")

    if settings.semantic_match_threshold < 0 or settings.semantic_match_threshold > 1:
        raise ValueError("semantic_match_threshold must be between 0 and 1")

    if settings.port < 1 or settings.port > 65535:
        raise ValueError("Port must be between 1 and 65535")

    return True
