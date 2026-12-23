# syntax=docker/dockerfile:1
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Install runtime dependencies from pyproject (no dev tools in the image)
COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir .

# Run as a non-root user
RUN useradd --create-home appuser
USER appuser

# Cloud Run provides $PORT at runtime; default to 8080 locally
ENV PORT=8080
EXPOSE 8080

# exec form so SIGTERM reaches uvicorn (clean shutdown, avoids exit code 137)
CMD exec uvicorn plaintender.api.app:app --host 0.0.0.0 --port ${PORT}
