from dataclasses import dataclass
from decimal import Decimal


@dataclass
class ProductModel:
    product_id: int
    product_name: str
    price:Decimal
    category_id: int

