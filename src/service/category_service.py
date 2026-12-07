from unicodedata import category

from models.category_model import CategoryModel
from utils.mysql_dal import mysql_dal

#Insert Categories to mysql DB
class CategoryService:

    def insert_categories(
            self, categories: list[CategoryModel]
) -> int:

        sql = """
            INSERT INTO categories (
                category_id,
                category_name
            )
            VALUES (%s, %s)
            """
        VALUES = [
            (
                category.category_id,
                category.category_name
            )
            for category in categories
        ]

        connection = mysql_dal.connect()

        try:
            with connection.cursor() as cursor:
                cursor.executemany(sql, VALUES)
                connection.commit()

                return cursor.rowcount

        except Exception:
            connection.rollback()
            raise
        
        finally:
            connection.close()

category_service = CategoryService()