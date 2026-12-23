from __future__ import annotations

from pydantic import BaseModel, Field


class RideMetricsResponse(BaseModel):
    total_rides: int = Field(..., ge=0)
    revenue: float = Field(..., ge=0)
    average_fare: float = Field(..., ge=0)
    peak_hour: int = Field(..., ge=0, le=23)


class CitySummary(BaseModel):
    city: str
    rides: int
    revenue: float


class TopDriver(BaseModel):
    driver_id: str
    rating: float
    completed_rides: int
    revenue: float
