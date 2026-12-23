from __future__ import annotations

from typing import Dict, List

from fastapi import FastAPI, HTTPException, Query

from backend.app.config import settings
from backend.app.schemas import CitySummary, RideMetricsResponse, TopDriver

app = FastAPI(title=settings.app_name, version=settings.api_version)


@app.get("/health")
def health_check() -> Dict[str, str]:
    return {"status": "ok", "service": settings.app_name, "environment": settings.environment}


@app.get("/metrics")
def get_metrics() -> RideMetricsResponse:
    return RideMetricsResponse(
        total_rides=127_430,
        revenue=4_823_185.72,
        average_fare=37.84,
        peak_hour=18,
    )


@app.get("/cities")
def get_city_summary() -> List[CitySummary]:
    return [
        CitySummary(city="San Francisco", rides=18540, revenue=752200.31),
        CitySummary(city="New York", rides=20780, revenue=860100.74),
        CitySummary(city="Chicago", rides=13980, revenue=591800.16),
    ]


@app.get("/top-drivers")
def get_top_drivers(limit: int = Query(default=5, ge=1, le=20)) -> List[TopDriver]:
    return [
        TopDriver(driver_id="drv_001", rating=4.9, completed_rides=128, revenue=18210.21),
        TopDriver(driver_id="drv_002", rating=4.8, completed_rides=116, revenue=17130.43),
        TopDriver(driver_id="drv_003", rating=4.9, completed_rides=110, revenue=16850.19),
    ][:limit]
