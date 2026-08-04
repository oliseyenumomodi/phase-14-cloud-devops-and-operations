# Runbook: Platform API Down

1. Confirm scope from the external smoke check and Prometheus.
2. Check proxy and API container state.
3. Inspect recent deployment and current image digest.
4. Check host disk, memory and database readiness.
5. Roll back when the incident followed a deployment.
6. Restore service before conducting deep diagnosis where safe.
7. Communicate user impact and next update time.
8. Preserve logs and timeline.
