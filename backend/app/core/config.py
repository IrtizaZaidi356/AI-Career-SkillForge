
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Career & SkillForge API"
    app_version: str = "0.1.0"

    api_prefix: str = "/api"

    frontend_url: str = "http://localhost:5173"

    database_url: str = (
        "postgresql+psycopg://skillforge_app:"
        "admin!123@127.0.0.1:5432/ai_career_skillforge"
    )

    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen3:4b"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
