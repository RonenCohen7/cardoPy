from dataclasses import dataclass
from datetime import datetime


@dataclass
class RideSessionModel:
    session_id: int
    device_id: int
    started_at: datetime
    ended_at: datetime
    duration_minutes: int
    distance_km: float
    country: str
    connection_type:str
    connected_devices: int
    battery_start: int
    battery_end: int