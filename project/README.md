# Production Deployment and Monitoring Platform

A production-simulation capstone for Phase 14.

## Components
- FastAPI application with health, readiness and Prometheus metrics;
- PostgreSQL 18;
- Caddy reverse proxy;
- production non-root Dockerfile;
- Docker Compose networks, health checks and persistent volumes;
- Prometheus rules;
- Grafana provisioning and dashboard;
- OpenTelemetry Collector;
- GitHub Actions CI;
- protected deployment workflow with OIDC placeholder;
- AWS sandbox Terraform reference;
- smoke, deploy, rollback, backup and restore scripts;
- SLO, runbook, change and incident documents.

## Local start
Copy `.env.example` to `.env`, replace local secrets, then:
```bash
docker compose up --build
```

Open:
- application: `http://localhost:8080/health`
- Grafana: `http://127.0.0.1:3000`

## Tests
```bash
PYTHONPATH=app python -m unittest discover -s app/tests -v
```

## Production limitations
No cloud resources, paid services, domain, certificate, registry image, external alert receiver or production secrets are created by this pack. Review and approve every infrastructure plan before applying it.
