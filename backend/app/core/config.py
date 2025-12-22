"""Configuration settings for the application."""
from pydantic_settings import BaseSettings
from typing import List
import os
from pathlib import Path


class Settings(BaseSettings):
    """Application settings."""
    
    # Gemini API (for chat completions)
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.5-flash"  # Default to latest available model
    
    # Grok/xAI API (optional - legacy)
    GROK_API_KEY: str = ""
    GROK_MODEL: str = "grok-beta"
    GROK_BASE_URL: str = "https://api.x.ai/v1"
    
    # OpenAI (optional - only needed if you want to use OpenAI embeddings instead of free local)
    OPENAI_API_KEY: str = ""
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # AI Provider Selection
    USE_GEMINI: bool = True  # Use Gemini for chat
    USE_GROK: bool = False  # Use Grok for chat (legacy)
    USE_FREE_CHAT: bool = False  # Use free context-based chat
    
    # Embedding Provider Selection
    USE_GEMINI_EMBEDDINGS: bool = True  # Use Gemini for embeddings
    USE_FREE_EMBEDDINGS: bool = False  # Use free local embeddings (sentence-transformers)
    # If both are False, will use OpenAI embeddings (requires OPENAI_API_KEY)
    
    # Database
    DATABASE_URL: str
    
    # Qdrant
    QDRANT_URL: str
    QDRANT_API_KEY: str
    QDRANT_COLLECTION_NAME: str = "physical_ai_textbook"
    
    # FastAPI
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    CORS_ORIGINS: str = "http://localhost:3000,https://panaversity.github.io,https://zeeshan-shahnawaz.github.io"
    
    # Environment
    ENVIRONMENT: str = "development"
    
    # RAG Configuration
    MAX_CONTEXT_CHUNKS: int = 5
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS origins from comma-separated string."""
        origins = [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
        # Debug: Print parsed origins
        print(f"🔍 Parsed CORS origins: {origins}")
        return origins
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True
        # Look for .env in the backend directory
        @classmethod
        def customise_sources(cls, init_settings, env_settings, file_secret_settings):
            # Get the backend directory
            backend_dir = Path(__file__).parent.parent.parent
            env_file_path = backend_dir / ".env"
            return (
                init_settings,
                env_settings,
                file_secret_settings,
            )


# Try to load settings, with helpful error message if .env is missing
try:
    settings = Settings()
except Exception as e:
    backend_dir = Path(__file__).parent.parent.parent
    env_file = backend_dir / ".env"
    if not env_file.exists():
        raise FileNotFoundError(
            f"\n❌ ERROR: .env file not found!\n"
            f"Expected location: {env_file}\n"
            f"\nPlease create a .env file in the backend folder with:\n"
            f"- GEMINI_API_KEY (required)\n"
            f"- DATABASE_URL (required)\n"
            f"- QDRANT_URL (required)\n"
            f"- QDRANT_API_KEY (required)\n"
            f"- USE_FREE_EMBEDDINGS=true (recommended)\n"
        ) from e
    raise

