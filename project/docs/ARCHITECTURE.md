# Production Platform Architecture

## Public path
Client → DNS → TLS/reverse proxy → API.

## Private path
API → PostgreSQL on the internal application network.

## Telemetry path
API → Prometheus metrics endpoint and OpenTelemetry Collector.

## Administration
Grafana binds to loopback in the local lab. Cloud administration should use an approved private access path.

## Release identity
Each release records semantic version, commit SHA and immutable image digest.

## Security principles
- no public database port;
- non-root application image;
- minimum CI permissions;
- OIDC for cloud identity;
- secrets injected at runtime;
- encrypted cloud storage;
- no public SSH in the reference infrastructure.
