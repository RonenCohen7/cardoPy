from optparse import Values

from models.customer_model import CustomerModel
from utils.mysql_dal import mysql_dal


class CustomerService:

    #insert customers into mysql DB
    def insert_customers(
            self, customers:list[CustomerModel]
            ) -> int:

        sql = """
                INSERT INTO customers (
                    customer_id,
                    first_name,
                    last_name,
                    email,
                    phone,
                    country,
                    created_at
                )
                VALUES(%s,%s,%s,%s,%s,%s,%s)

                """
        values = [
            (
                customer.customer_id,
                customer.first_name,
                customer.last_name,
                customer.email,
                customer.phone,
                customer.country,
                customer.created_at
            )
            for customer in customers
        ]
        connection = mysql_dal.connect()

        try:
            with connection.cursor() as cursor:
                # cursor.execute(sql, values). - One Line customer
                cursor.executemany(sql,values)
                
                connection.commit()

                return cursor.rowcount
        except Exception:
            connection.rollback()
            raise

        
        finally:
            connection.close()

customer_service = CustomerService()