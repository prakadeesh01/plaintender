"""Application settings, read from environment variables and .env."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration.

    Attributes:
        app_name: Display name shown on the site.
        git_sha: The deployed commit, injected at build time; "dev" locally.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "PlainTender"
    git_sha: str = "dev"


settings = Settings()
