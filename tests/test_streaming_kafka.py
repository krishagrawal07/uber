from streaming.kafka_producer import serialize_event


def test_serialize_event_returns_json_object() -> None:
    payload = serialize_event(
        ride_id="ride_123",
        driver_id="drv_001",
        passenger_id="psg_001",
        pickup_location="SF",
        drop_location="SJ",
        pickup_lat=37.7749,
        pickup_long=-122.4194,
        drop_lat=37.3382,
        drop_long=-121.8863,
        ride_status="completed",
        ride_type="economy",
        fare=22.5,
        distance=12.3,
        duration=840,
        surge_multiplier=1.1,
        payment_type="card",
        city="San Francisco",
        country="US",
        timestamp="2026-07-20T10:00:00Z",
    )

    assert "ride_id" in payload
    assert "driver_id" in payload
    assert payload.count("\"") >= 4
