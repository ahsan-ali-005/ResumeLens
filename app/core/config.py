from typing import List
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL : str
    SECRET_KEY : str
    ALGORITHM : str
    REDIS_URL : str
    MAIL_USERNAME: str
    MAIL_PASSWORD: str
    MAIL_FROM: str
    RESEND_API_KEY : str
    MAIL_PORT: int
    MAIL_SERVER: str
    MAIL_STARTTLS: bool
    MAIL_SSL_TLS: bool
    USE_CREDENTIALS: bool
    DOMAIN_URL : str
    CELERY_BACKEND : str
    CELERY_BROKER : str
    ALLOWED_ORIGINS : List[str]
    FRONTEND_URL : str
    GOOGLE_API_KEY : str
    LLM_MODEL : str
    SUPABASE_URL : str
    SUPABASE_SECRET_KEY : str
    class Config:
        env_file = ".env"


settings = Settings()