from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "ride-analytics-api"
    environment: str = "local"
    api_version: str = "0.1.0"

    model_config = SettingsConfigDict(env_prefix="RIDE_", case_sensitive=False)


settings = Settings()
