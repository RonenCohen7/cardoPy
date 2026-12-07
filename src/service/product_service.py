from mimetypes import init

from models.product_model import ProductModel
from utils.mysql_dal import mysql_dal

class ProductService:

    #insert product into MySql DB
    def insert_products(
            self, products: list[ProductModel]
    ) -> init:

        sql = """
            INSERT INTO products(
                product_id,
                product_name,
                price,
                category_id
                )
                values(%s, %s, %s, %s)

            """
        values = [
            (
                product.product_id,
                product.product_name,
                product.price,
                product.category_id
            )
            for product in products
        ]

        connection = mysql_dal.connect()

        try:
            with connection.cursor() as cursor:
                cursor.executemany(sql, values)
                connection.commit()

                return cursor.rowcount

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

product_service = ProductService()
            