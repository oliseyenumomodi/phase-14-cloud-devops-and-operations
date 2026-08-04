from __future__ import annotations
import logging
import time
import uuid
from contextlib import contextmanager

import psycopg
from fastapi import FastAPI, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

from domain import DependencyState, readiness
from settings import load_settings

settings = load_settings()
app = FastAPI(title="Production Platform API", version=settings.version)
logger = logging.getLogger("production-platform")

REQUESTS = Counter(
    "platform_http_requests_total",
    "HTTP requests by method, path and status.",
    ["method", "path", "status"],
)
LATENCY = Histogram(
    "platform_http_request_duration_seconds",
    "HTTP request duration by path.",
    ["path"],
)

@contextmanager
def database():
    connection = psycopg.connect(settings.database_url, connect_timeout=3)
    try:
        yield connection
    finally:
        connection.close()

@app.middleware("http")
async def request_observability(request: Request, call_next):
    request_id = request.headers.get("x-request-id") or str(uuid.uuid4())
    started = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        logger.exception("request_failed", extra={"request_id": request_id})
        raise
    duration = time.perf_counter() - started
    route = request.url.path
    REQUESTS.labels(request.method, route, str(response.status_code)).inc()
    LATENCY.labels(route).observe(duration)
    response.headers["x-request-id"] = request_id
    return response

@app.get("/health")
def health() -> dict[str, object]:
    return {
        "ok": True,
        "version": settings.version,
        "commit": settings.commit_sha,
        "environment": settings.environment,
    }

@app.get("/ready")
def ready(response: Response) -> dict[str, object]:
    database_ok = False
    migrations_ok = False
    try:
        with database() as connection:
            database_ok = connection.execute("SELECT 1").fetchone() == (1,)
            connection.execute(
                "CREATE TABLE IF NOT EXISTS schema_metadata "
                "(key text primary key, value text not null)"
            )
            migrations_ok = True
            connection.commit()
    except Exception:
        logger.exception("readiness_database_failure")

    ok, failures = readiness(
        DependencyState(database=database_ok, migrations_current=migrations_ok)
    )
    if not ok:
        response.status_code = 503
    return {"ready": ok, "failures": failures}

@app.get("/api/messages")
def list_messages() -> dict[str, object]:
    with database() as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS messages "
            "(message_id bigserial primary key, body text not null, created_at timestamptz default now())"
        )
        rows = connection.execute(
            "SELECT message_id, body, created_at FROM messages ORDER BY message_id DESC LIMIT 20"
        ).fetchall()
        connection.commit()
    return {
        "items": [
            {"id": row[0], "body": row[1], "createdAt": row[2].isoformat()}
            for row in rows
        ]
    }

@app.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
