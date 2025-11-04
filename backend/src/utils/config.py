"""Configuration management for Pitch Doctor backend."""

from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    # AWS Configuration
    aws_region: str = "us-east-1"
    aws_account_id: str = ""

    # DynamoDB
    dynamodb_table_prefix: str = "pitch-doctor"

    # Amazon Bedrock
    bedrock_model_id: str = "anthropic.claude-3-sonnet-20240229-v1:0"
    bedrock_agent_runtime_region: str = "us-east-1"

    # Application
    log_level: str = "INFO"
    environment: str = "development"

    # API
    api_title: str = "Pitch Doctor API"
    api_version: str = "1.0.0"
    api_description: str = "AI-powered coaching assistant for youth soccer coaches"

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
