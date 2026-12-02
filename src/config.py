from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

from src.paths import PROJECT_ROOT


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    openai_api_key: str = ""
    openai_base_url: str = "https://aiportalapi.stu-platform.live/jpe"
    openai_model: str = "DeepSeek-V4-Flash"
    embedding_model: str = "text-embedding-3-small"

    retrieval_top_k: int = 4
    host: str = "0.0.0.0"
    port: int = 7860


@lru_cache
def get_settings() -> Settings:
    return Settings()
