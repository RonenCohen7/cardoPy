from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class OrderModel:
    order_id: int
    customer_id: int
    order_date: datetime
    total_amount:Decimal
    status: str