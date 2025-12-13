"""
Application settings using Pydantic settings management.
Loads from environment variables with defaults.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )

    # App settings
    app_name: str = "AI Trading MVP"
    app_version: str = "0.1.0"
    debug: bool = False
    environment: str = "development"

    # Server settings
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = True

    # Database settings
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/trading_mvp"
    database_echo: bool = False
    database_pool_size: int = 5
    database_max_overflow: int = 10

    # Redis settings
    redis_url: Optional[str] = None  # "redis://localhost:6379/0"
    redis_enabled: bool = False

    # Neo4j settings (for GraphRAG)
    neo4j_uri: Optional[str] = None  # "bolt://localhost:7687"
    neo4j_user: Optional[str] = None
    neo4j_password: Optional[str] = None
    neo4j_enabled: bool = False

    # Blob storage settings
    blob_store_type: str = "local"  # "local" or "s3"
    blob_store_path: str = "./data/blobs"
    s3_bucket: Optional[str] = None
    s3_region: Optional[str] = None

    # LLM settings
    llm_provider: str = "stub"  # "stub", "openai", "anthropic"
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None

    # Logging settings
    log_level: str = "INFO"
    log_format: str = "json"  # "json" or "text"

    # CORS settings
    cors_origins: list[str] = ["*"]
    cors_allow_credentials: bool = True
    cors_allow_methods: list[str] = ["*"]
    cors_allow_headers: list[str] = ["*"]


# Global settings instance
settings = Settings()
