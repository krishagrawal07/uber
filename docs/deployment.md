# Deployment Guide

1. Copy `.env.example` to `.env` and adjust sensitive values.
2. Run `docker compose -f docker/docker-compose.yml up -d`.
3. Start the API with `uvicorn backend.app.main:app --host 0.0.0.0 --port 8000`.
4. Run tests with `pytest tests/test_api.py tests/test_streaming_generator.py`.
