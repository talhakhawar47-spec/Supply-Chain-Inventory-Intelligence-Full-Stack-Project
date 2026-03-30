"""Application configuration module for FastAPI using Pydantic Settings."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment or .env file."""

    SECRET_KEY: str = "super-secret-key"
    DATABASE_URL: str = "postgresql://postgres:postgres@db:5432/supply_chain_db"
    JWT_SECRET_KEY: str = "jwt-super-secret"
    JWT_ACCESS_TOKEN_EXPIRES_MINUTES: int = 480  # 8 hours

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

# Instantiate a global settings object for importing throughout the app
settings = Settings()
