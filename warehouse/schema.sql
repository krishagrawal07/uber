CREATE TABLE IF NOT EXISTS dim_drivers (
    driver_id VARCHAR(64) PRIMARY KEY,
    city VARCHAR(128),
    rating DECIMAL(3,2),
    active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_passengers (
    passenger_id VARCHAR(64) PRIMARY KEY,
    city VARCHAR(128),
    created_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_locations (
    location_id SERIAL PRIMARY KEY,
    city VARCHAR(128) NOT NULL,
    country VARCHAR(64) NOT NULL,
    pickup_lat DECIMAL(9,6),
    pickup_long DECIMAL(9,6),
    drop_lat DECIMAL(9,6),
    drop_long DECIMAL(9,6)
);

CREATE TABLE IF NOT EXISTS dim_time (
    time_id SERIAL PRIMARY KEY,
    event_date DATE NOT NULL,
    event_hour SMALLINT NOT NULL,
    event_minute SMALLINT NOT NULL,
    event_timestamp TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_payments (
    payment_id SERIAL PRIMARY KEY,
    payment_type VARCHAR(32) NOT NULL,
    payment_status VARCHAR(32) DEFAULT 'completed'
);

CREATE TABLE IF NOT EXISTS fact_rides (
    ride_id VARCHAR(64) PRIMARY KEY,
    driver_id VARCHAR(64) REFERENCES dim_drivers(driver_id),
    passenger_id VARCHAR(64) REFERENCES dim_passengers(passenger_id),
    location_id INT REFERENCES dim_locations(location_id),
    time_id INT REFERENCES dim_time(time_id),
    payment_id INT REFERENCES dim_payments(payment_id),
    ride_status VARCHAR(32),
    ride_type VARCHAR(32),
    fare DECIMAL(10,2),
    distance DECIMAL(10,2),
    duration INT,
    surge_multiplier DECIMAL(4,2),
    created_at TIMESTAMP NOT NULL
);
