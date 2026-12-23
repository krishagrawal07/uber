from __future__ import annotations

import json
import logging
from typing import Any, Dict, TYPE_CHECKING

if TYPE_CHECKING:
    from kafka import KafkaProducer as KafkaClientProducer

logger = logging.getLogger("ride-analytics.kafka")


def serialize_event(
    ride_id: str,
    driver_id: str,
    passenger_id: str,
    pickup_location: str,
    drop_location: str,
    pickup_lat: float,
    pickup_long: float,
    drop_lat: float,
    drop_long: float,
    ride_status: str,
    ride_type: str,
    fare: float,
    distance: float,
    duration: int,
    surge_multiplier: float,
    payment_type: str,
    city: str,
    country: str,
    timestamp: str,
) -> str:
    payload: Dict[str, Any] = {
        "ride_id": ride_id,
        "driver_id": driver_id,
        "passenger_id": passenger_id,
        "pickup_location": pickup_location,
        "drop_location": drop_location,
        "pickup_lat": pickup_lat,
        "pickup_long": pickup_long,
        "drop_lat": drop_lat,
        "drop_long": drop_long,
        "ride_status": ride_status,
        "ride_type": ride_type,
        "fare": fare,
        "distance": distance,
        "duration": duration,
        "surge_multiplier": surge_multiplier,
        "payment_type": payment_type,
        "city": city,
        "country": country,
        "timestamp": timestamp,
    }
    return json.dumps(payload)


class RideKafkaProducer:
    def __init__(self, bootstrap_servers: str = "localhost:9092", topic: str = "rides") -> None:
        self.bootstrap_servers = bootstrap_servers
        self.topic = topic

        try:
            from kafka import KafkaProducer
        except Exception as exc:  # pragma: no cover - import guard for optional runtime dependency
            raise RuntimeError("Kafka client dependency is unavailable in this environment") from exc

        self.producer = KafkaProducer(
            bootstrap_servers=[bootstrap_servers],
            value_serializer=lambda value: value.encode("utf-8"),
        )

    def send(self, event_payload: str) -> None:
        self.producer.send(self.topic, value=event_payload)
        logger.info("event published to kafka", extra={"topic": self.topic, "payload": event_payload})

    def close(self) -> None:
        self.producer.close()
