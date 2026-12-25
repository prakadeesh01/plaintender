# syntax=docker/dockerfile:1
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# pyproject.toml says which packages; the lock file says which exact versions
COPY pyproject.toml requirements.lock.txt ./
COPY src ./src
RUN pip install --no-cache-dir -c requirements.lock.txt .

RUN useradd --create-home appuser
USER appuser

# Build-time commit stamp, shown on the home page (defaults to "dev" locally)
ARG GIT_SHA=dev
ENV GIT_SHA=${GIT_SHA}

ENV PORT=8080
EXPOSE 8080

CMD exec uvicorn plaintender.api.app:app --host 0.0.0.0 --port ${PORT}
