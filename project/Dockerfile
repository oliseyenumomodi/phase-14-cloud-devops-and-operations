# syntax=docker/dockerfile:1.9
FROM python:3.14-slim AS builder

ENV PIP_DISABLE_PIP_VERSION_CHECK=1     PIP_NO_CACHE_DIR=1
WORKDIR /build
COPY app/requirements.txt .
RUN python -m venv /opt/venv  && /opt/venv/bin/pip install --requirement requirements.txt

FROM python:3.14-slim AS runtime

ARG APP_VERSION=0.0.0-dev
ARG COMMIT_SHA=local
LABEL org.opencontainers.image.version=$APP_VERSION       org.opencontainers.image.revision=$COMMIT_SHA       org.opencontainers.image.source="Illumination Gate Phase 14 capstone"

ENV PATH="/opt/venv/bin:$PATH"     PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1     APP_VERSION=$APP_VERSION     COMMIT_SHA=$COMMIT_SHA

RUN groupadd --system app  && useradd --system --gid app --home-dir /app app
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
COPY --chown=app:app app/ /app/
USER app

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3   CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)"

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]
