from typing import Literal
from urllib.parse import urlparse

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_SECRET_VALUES = {
    "",
    "change-me",
    "changeme",
    "secret",
    "password",
    "postgres",
}


class Settings(BaseSettings):
    app_env: Literal["development", "staging", "production"] = "development"
    database_url_api: str = ""

    model_config = SettingsConfigDict(
        env_file=(".env", "apps/api/.env"),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    @model_validator(mode="after")
    def refuse_default_secrets_outside_development(self) -> "Settings":
        if self.app_env == "development":
            return self

        value = self.database_url_api.strip()
        if value.lower() in DEFAULT_SECRET_VALUES:
            raise ValueError("DATABASE_URL_API must be set outside development")

        parsed = urlparse(value)
        password = parsed.password
        if (
            not parsed.scheme
            or not parsed.hostname
            or (password is not None and password.lower() in DEFAULT_SECRET_VALUES)
        ):
            raise ValueError("DATABASE_URL_API must not use empty or default credentials outside development")

        return self


settings = Settings()
