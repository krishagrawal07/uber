# Data Flow

Ride generator -> Kafka -> Spark -> MinIO raw landing -> dbt models -> Warehouse -> FastAPI -> Grafana

This modular shape allows independent scaling of event producers, stream processing, and analytics consumers.
