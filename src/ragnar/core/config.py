
from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    bot_token: SecretStr

    environment: Literal["development", "testing", "production"] = "development"
    debug: bool = False
    log_level: str = "INFO"

    db_host: str = "127.0.0.1"
    db_port: int = 5432
    db_name: str = "studypilot"
    db_user: str = "studypilot"
    db_password: SecretStr = Field(validation_alias="POSTGRES_PASSWORD")
@lru_cache
def get_settings() -> Settings:
    return Settings()
