from dataclasses import dataclass
from datetime import datetime


@dataclass
class DeviceEventModel:
    event_id: int
    device_id: int
    event_type: str
    event_timestamp:datetime
    firmware_version: str
    battery_level:int
    severity:str
    message: str
