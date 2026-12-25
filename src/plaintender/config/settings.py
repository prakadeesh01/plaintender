"""Application settings, read from environment variables and .env."""

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration.

    Attributes:
        app_name: Display name shown on the site.
        git_sha: The deployed commit, injected at build time; "dev" locally.
        database_url_owner: Address of the login that can change tables. Used on
            the laptop and by the nightly update, never by the website.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "PlainTender"
    git_sha: str = "dev"
    database_url_owner: SecretStr = SecretStr("")


settings = Settings()
