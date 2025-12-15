"""
Configuration module for Talan Garage application.
Handles environment variables and application settings.
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings and configuration."""
    
    # Application
    APP_TITLE: str = "Penny Procurement Chatbot API"
    APP_VERSION: str = "1.0.0"
    
    # Database
    DATABASE_URL: str = ""
    LANGGRAPH_DB_URI: str = ""
    
    # MongoDB
    MONGODB_URI: str = "mongodb://admin:password123@localhost:27017/penny_db?authSource=admin"
    
    # OpenAI
    OPENAI_API_KEY: str = ""
    
    # CORS
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3001",

    ]
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    RELOAD: bool = True
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()
