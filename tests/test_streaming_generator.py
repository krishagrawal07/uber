from __future__ import annotations

from itertools import islice

from streaming.ride_generator import RideEventGenerator


def test_ride_generator_emits_expected_fields() -> None:
    generator = RideEventGenerator(batch_size=1, sleep_seconds=0)
    event = next(islice(generator.generate(), 1, None))

    assert event.ride_id.startswith("ride_")
    assert event.driver_id.startswith("drv_")
    assert event.passenger_id.startswith("psg_")
    assert event.city in {"San Francisco", "New York", "Chicago", "London", "Berlin"}
    assert event.fare > 0
    assert event.distance > 0
    assert event.duration > 0
