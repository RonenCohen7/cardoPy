from dataclasses import dataclass
from decimal import Decimal

@dataclass
class OrderItemModel:
    order_item_id: int
    order_id: int
    product_id: int
    quantity: int
    unit_price: Decimal
