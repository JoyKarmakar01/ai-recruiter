from pydantic import BaseSettings, AnyUrl


class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Recruiter"
    API_V1_STR: str = "/api/v1"

    BACKEND_CORS_ORIGINS: list[str] = ["http://localhost:3000"]

    POSTGRES_HOST: str = "db"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "ai_recruiter"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"

    REDIS_URL: str = "redis://redis:6379/0"

    S3_ENDPOINT_URL: AnyUrl | None = None
    S3_BUCKET_NAME: str = "ai-recruiter-resumes"
    S3_ACCESS_KEY: str | None = None
    S3_SECRET_KEY: str | None = None

    JWT_SECRET_KEY: str = "CHANGE_ME"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    EMBEDDING_MODEL_NAME: str = "text-embedding-3-small"
    LLM_MODEL_NAME: str = "gpt-4.1-mini"

    class Config:
        env_file = ".env"


settings = Settings()
