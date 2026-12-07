from dataclasses import dataclass
from datetime import datetime

@dataclass
class CustomerModel:
    customer_id: int
    first_name: str
    last_name: str
    email: str
    phone: str
    country: str
    created_at: datetime