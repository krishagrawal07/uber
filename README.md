# Real-Time Ride Analytics Platform

A production-style real-time ride analytics platform that mirrors the architecture of modern streaming data platforms.

## Architecture

Ride generator -> Kafka/Redpanda -> Spark Structured Streaming -> MinIO raw landing zone -> Warehouse + dbt -> FastAPI analytics -> Grafana dashboards

## Repository Layout

- `backend/` - FastAPI service and shared domain models
- `streaming/` - event generation and streaming producers
- `spark/` - Spark Structured Streaming jobs with watermarks, deduplication, checkpointing
- `warehouse/` - warehouse schema and SQL assets
- `dbt/` - dbt project for staging/intermediate/mart models
- `airflow/` - orchestration DAGs
- `dashboard/` - Grafana provisioning and dashboards
- `infra/` - Terraform or environment configuration
- `docker/` - container definitions and Compose
- `monitoring/` - Prometheus/Grafana config
- `tests/` - integration, API, streaming, and load tests
- `docs/` - architecture and deployment docs
- `scripts/` - operational scripts

## Quick Start

```bash
cd docker
docker compose up -d
```

## Service Endpoints

- API: http://localhost:8000
- Grafana: http://localhost:3000
- MinIO: http://localhost:9001
- Airflow: http://localhost:8080
- Prometheus: http://localhost:9090
- PostgreSQL: localhost:5432

## Notes

This repository intentionally starts with the production skeleton and a runnable API surface. The remaining layers will be expanded incrementally.
