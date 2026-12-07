
from dataclasses import dataclass
from datetime import datetime



@dataclass
class DeviceModel:
    device_id: int
    customer_id: int
    product_id: int
    serial_number: str
    firmware_version: str
    registered_at: datetime
    last_connect_at: datetime
    is_active:bool
    
