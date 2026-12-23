with source as (
    select * from {{ source('warehouse', 'raw_rides') }}
)

select
    ride_id,
    driver_id,
    passenger_id,
    city,
    country,
    fare,
    distance,
    duration,
    surge_multiplier,
    payment_type,
    timestamp as event_timestamp,
    ride_status,
    ride_type
from source
