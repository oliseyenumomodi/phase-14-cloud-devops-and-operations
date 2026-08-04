# SLO and Alert Register

## Availability SLO
Target: 99.5% successful external requests over a rolling 30-activities window.

## Latency objective
95% of normal API requests complete within one second over a rolling 30-activities window.

## Error-rate indicator
5xx responses divided by all completed requests.

## Alert principles
- API down for two minutes: critical.
- 5xx ratio above five percent for ten minutes: warning.
- p95 latency above one second for ten minutes: warning.
- backup older than the approved RPO: operational alert.
- restore verification failure: critical operational alert.

These are instructional starting objectives, not universal promises. Adjust them to the user impact, architecture and business commitment.
