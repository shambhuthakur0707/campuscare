from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    database_url: str = "postgresql+psycopg://campus:campus@localhost:5432/campuscare"
    redis_url: str = "redis://localhost:6379/0"
    qdrant_url: str = "http://localhost:6333"
    llm_api_key: str = ""
    supervisor_api_key: str = ""
    cors_origins: str = "http://localhost:3000,http://localhost:3001,http://localhost:3002"
    hitl_cost_threshold: float = 500
    hitl_min_confidence: float = 0.6


settings = Settings()
