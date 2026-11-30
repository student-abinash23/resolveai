import os
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "ResolveAI - Intelligent IT Service Desk"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Database: Defaults to SQLite for immediate zero-config operation;
    # set to mysql+pymysql://user:pass@host:3306/resolveai to use MySQL
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        f"sqlite:///{os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'resolveai.db'))}"
    )
    
    # Google Gemini
    GEMINI_API_KEY: Optional[str] = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    
    # Vector DB / Chroma
    CHROMA_PERSIST_DIR: str = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "data", "chroma_db")
    )
    
    # ML Models path
    MODEL_DIR: str = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "ml", "saved_models")
    )

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()
