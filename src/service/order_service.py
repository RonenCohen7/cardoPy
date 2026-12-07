

from models.order_model import OrderModel
from models.order_item_model import OrderItemModel
from utils.mysql_dal import mysql_dal


class OrderService:

    def insert_orders(
            self, 
            orders: list[OrderModel],
            order_items: list[OrderItemModel]
    ) -> tuple[int, int]:

        orders_sql = """
            INSERT INTO orders (
                order_id,
                customer_id,
                order_date,
                total_amount,
                status
            )
            values (%s, %s,%s, %s, %s)
        """

        items_sql = """
            INSERT INTO order_items(
                order_item_id,
                order_id,
                product_id,
                quantity,
                unit_price
            )
            values (%s, %s, %s, %s, %s)

            """

        order_values = [
            (
                order.order_id,
                order.customer_id,
                order.order_date,
                order.total_amount,
                order.status
            )
            for order in orders
        ]

        items_values = [
            (
                item.order_item_id,
                item.order_id,
                item.product_id,
                item.quantity,
                item.unit_price
            )

            for item in order_items
        ]

        connection = mysql_dal.connect()

        try:
            connection.start_transaction()

            with connection.cursor() as cursor:
                cursor.executemany(orders_sql, order_values)
                insert_orders = cursor.rowcount

                cursor.executemany(items_sql, items_values)
                insert_items = cursor.rowcount

                connection.commit()

                return insert_orders, insert_items

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

order_service = OrderService()

