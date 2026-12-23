from __future__ import annotations

import json
import random
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, Iterator


@dataclass(frozen=True)
class RideEvent:
    ride_id: str
    driver_id: str
    passenger_id: str
    pickup_location: str
    drop_location: str
    pickup_lat: float
    pickup_long: float
    drop_lat: float
    drop_long: float
    ride_status: str
    ride_type: str
    fare: float
    distance: float
    duration: int
    surge_multiplier: float
    payment_type: str
    city: str
    country: str
    timestamp: str

    def as_dict(self) -> Dict[str, Any]:
        return self.__dict__


CITIES = {
    "San Francisco": "US",
    "New York": "US",
    "Chicago": "US",
    "London": "GB",
    "Berlin": "DE",
}


class RideEventGenerator:
    def __init__(self, batch_size: int = 1000, sleep_seconds: float = 0.2) -> None:
        self.batch_size = batch_size
        self.sleep_seconds = sleep_seconds

    def generate(self) -> Iterator[RideEvent]:
        while True:
            for _ in range(self.batch_size):
                city = random.choice(list(CITIES.keys()))
                ride_id = f"ride_{int(time.time_ns())}_{random.randint(1000, 9999)}"
                event = RideEvent(
                    ride_id=ride_id,
                    driver_id=f"drv_{random.randint(1000, 9999)}",
                    passenger_id=f"psg_{random.randint(1000, 9999)}",
                    pickup_location=f"{city} pickup zone",
                    drop_location=f"{city} drop zone",
                    pickup_lat=round(random.uniform(37.0, 42.0), 6),
                    pickup_long=round(random.uniform(-122.5, -73.9), 6),
                    drop_lat=round(random.uniform(37.0, 42.0), 6),
                    drop_long=round(random.uniform(-122.5, -73.9), 6),
                    ride_status=random.choice(["completed", "cancelled", "in_progress"]),
                    ride_type=random.choice(["economy", "premium", "xl"]),
                    fare=round(random.uniform(12.0, 90.0), 2),
                    distance=round(random.uniform(1.0, 20.0), 2),
                    duration=random.randint(120, 1800),
                    surge_multiplier=round(random.uniform(1.0, 2.2), 2),
                    payment_type=random.choice(["card", "cash", "wallet"]),
                    city=city,
                    country=CITIES[city],
                    timestamp=datetime.now(timezone.utc).isoformat(),
                )
                yield event
            time.sleep(self.sleep_seconds)


if __name__ == "__main__":
    generator = RideEventGenerator()
    for event in generator.generate():
        print(json.dumps(event.as_dict()))
