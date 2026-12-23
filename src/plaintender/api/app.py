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
    """Return a minimal landing page showing the deployed commit.

    Returns:
        A small HTML page with the app name and build identifier.
    """
    return f"<h1>{settings.app_name}</h1><p>build: {settings.git_sha}</p>"
