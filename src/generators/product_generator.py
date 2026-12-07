from decimal import Decimal
from itertools import product
from models.product_model import ProductModel


def generate_products() -> list[ProductModel]: #product name , price, category number
    products = [
        ProductModel(1, "PACKTALK PRO", Decimal("459.95"), 1),
        ProductModel(2, "PACKTALK EDGE", Decimal("389.95"), 1),
        ProductModel(3, "PACKTALK NEO", Decimal("299.95"), 1),
        ProductModel(4, "FREECOM 4X", Decimal("269.95"), 1),
        ProductModel(5, "FREECOM 2X", Decimal("209.95"), 1),
        ProductModel(6, "SPIRIT HD", Decimal("149.95"), 1),
        ProductModel(7, "SPIRIT", Decimal("99.95"), 1),
        ProductModel(8, "PACKTALK EDGE ORV", Decimal("399.95"), 2),
        ProductModel(9, "PACKTALK OUTDOOR", Decimal("249.95"), 3),
        ProductModel(10, "Cycling Communication Kit", Decimal("199.95"), 4),
        ProductModel(11, "Integrated Helmet Kit", Decimal("299.95"), 5),
        ProductModel(12, "JBL 45mm Speakers", Decimal("89.95"), 6),
        ProductModel(13, "Helmet Mounting Kit", Decimal("49.95"), 6),
        ProductModel(14, "Replacement Microphone", Decimal("29.95"), 6)
    ]

    return products