"""FastAPI app: the home page and a database-free health check."""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, PlainTextResponse

from plaintender.config.settings import settings

app = FastAPI(title=settings.app_name)


@app.get("/health", response_class=PlainTextResponse)
def health() -> str:
    """Return ok without touching the database.

    Returns:
        The literal string "ok", used later by the uptime check.
    """
    return "ok"


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    """Return a minimal landing page with a greeting and the deployed commit.

    Returns:
        A small HTML page with the app name, a one-line greeting and the build ID.
    """
    return (
        f"<h1>{settings.app_name}</h1>"
        "<p>Ask about UK public contracts in plain English.</p>"
        f"<p>build: {settings.git_sha}</p>"
    )
