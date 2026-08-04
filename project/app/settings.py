from __future__ import annotations
import os
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Settings:
    environment: str
    version: str
    commit_sha: str
    database_url: str
    otel_endpoint: str | None

def load_settings() -> Settings:
    database_url = os.environ.get("DATABASE_URL", "").strip()
    if not database_url:
        raise RuntimeError("DATABASE_URL is required.")
    return Settings(
        environment=os.environ.get("APP_ENV", "development"),
        version=os.environ.get("APP_VERSION", "0.0.0-dev"),
        commit_sha=os.environ.get("COMMIT_SHA", "local"),
        database_url=database_url,
        otel_endpoint=os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT"),
    )
