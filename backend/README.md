# Backend

FastAPI service exposing QA-friendly endpoints for test automation and metrics.

## Endpoints
- `GET /health` — health probe
- `POST /events` — validate and persist synthetic "ad events" or test events
- `GET /metrics/defect-leakage` — compute leakage from SQL function
- `GET /metrics/release-stability` — compute stability from SQL function
