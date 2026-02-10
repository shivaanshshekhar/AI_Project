"""
Configuration management for the AI Chatbot application.
This file handles loading and managing configuration from environment variables.
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Application
    app_name: str = "AI Chatbot"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Security
    secret_key: str = "your-secret-key-change-this-in-production"
    
    # Database (for future use)
    database_url: Optional[str] = None
    
    # LLM Configuration (for future use)
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    default_llm_model: str = "gpt-3.5-turbo"
    
    # Vector Store (for future use)
    vector_store_type: str = "chroma"  # Options: chroma, faiss
    chroma_persist_dir: str = "./storage/vector_store"
    
    class Config:
        env_file = "../.env"
        case_sensitive = False


# Create global settings instance
settings = Settings()


# LLM Configuration Helper
def get_llm_config():
    """Get LLM configuration based on available API keys"""
    if settings.openai_api_key:
        return {
            "provider": "openai",
            "api_key": settings.openai_api_key,
            "model": settings.default_llm_model
        }
    elif settings.anthropic_api_key:
        return {
            "provider": "anthropic",
            "api_key": settings.anthropic_api_key,
            "model": "claude-3-sonnet-20240229"
        }
    else:
        return {
            "provider": "dummy",
            "api_key": None,
            "model": "dummy"
        }
