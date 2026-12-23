# API Contract

The analytics service exposes the following contract:

- GET /health
- GET /metrics
- GET /cities
- GET /top-drivers

The current implementation is intentionally thin and type-safe to allow gradual expansion into warehouse-backed business logic.
