from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    MONGO_URI: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "email_ai_system"
    GROQ_API_KEY: Optional[str] = None
    SLACK_WEBHOOK_URL: Optional[str] = None
    PORT: int = 8000

    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'

settings = Settings()
