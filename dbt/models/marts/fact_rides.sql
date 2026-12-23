with staged as (
    select * from {{ ref('stg_rides') }}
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
    ride_status,
    ride_type,
    event_timestamp,
    payment_type
from staged
