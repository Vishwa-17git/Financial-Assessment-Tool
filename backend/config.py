import os
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # Database
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:password@localhost:5432/financial_health"
    )
    database_pool_size: int = int(os.getenv("DATABASE_POOL_SIZE", 10))
    database_max_overflow: int = int(os.getenv("DATABASE_MAX_OVERFLOW", 20))

    # JWT
    jwt_secret_key: str = os.getenv("JWT_SECRET_KEY", "change-me-in-production")
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = int(
        os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", 30)
    )
    jwt_refresh_token_expire_days: int = int(
        os.getenv("JWT_REFRESH_TOKEN_EXPIRE_DAYS", 7)
    )

    # OpenAI
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_model: str = "gpt-4"  # Fallback to gpt-4 if gpt-5 not available yet

    # Encryption
    encryption_master_key: str = os.getenv("ENCRYPTION_MASTER_KEY", "")

    # Environment
    environment: str = os.getenv("ENVIRONMENT", "development")
    debug: bool = os.getenv("DEBUG", "True").lower() == "true"
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    # CORS
    allowed_origins: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
        "https://yourdomain.com"
    ]

    # File Upload
    max_file_size: int = 50 * 1024 * 1024  # 50 MB
    allowed_file_extensions: List[str] = ["csv", "xlsx", "pdf"]

    # Data Management
    data_retention_days: int = int(os.getenv("DATA_RETENTION_DAYS", 2555))  # 7 years

    # Rate Limiting
    rate_limit_per_minute: int = int(os.getenv("RATE_LIMIT_PER_MINUTE", 100))

    # Financial Constants (India-specific)
    default_gst_rate: float = 0.18
    min_current_ratio_threshold: float = 1.0
    max_debt_to_equity_threshold: float = 3.0
    optimal_dso_days: int = 45
    optimal_dio_days: int = 45

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
