import random
from faker import Faker
from decimal import Decimal


from models.order_model import OrderModel
from models.order_item_model import OrderItemModel
from generators.product_generator import generate_products

fake = Faker("en-US")
Faker.seed(42)
random.seed(42)


def generate_orders(quantity: int) -> tuple[list[OrderModel], list[OrderItemModel]]:
    orders =[]
    order_items =[]

    products = generate_products()
    order_item_id = 1

    for order_id in range(1, quantity + 1):
        customer_id = random.randint(1,1000)
        total_amount = Decimal("0.00")

        selected_products = random.sample(
            products, random.randint(1,3)
        )

        for product in selected_products:
            item_quantity = random.randint(1,2)
            order_item = OrderItemModel(
                order_item_id=order_item_id,
                order_id=order_id,
                product_id=product.product_id,
                quantity=item_quantity,
                unit_price=product.price
            )

            order_items.append(order_item)

            total_amount += product.price * item_quantity

            order_item_id += 1

        order = OrderModel(
            order_id=order_id,
            customer_id=customer_id,
            order_date=fake.date_time_between(start_date="-1y", end_date="now")
            ,
            total_amount=total_amount,
            status=random.choice([
                "completed",
                "pending",
                "cancelled",
                "shipped"
            ])
        )
        orders.append(order)
    return orders, order_items
