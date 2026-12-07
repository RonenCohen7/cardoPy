
from http import client

from utils.mysql_dal import mysql_dal
from utils.mongo_dal import mongo_dal
from utils.app_config import app_config

class Extract:
    def extract_mysql(self) -> dict:
        tables = [
            "customers",
            "categories",
            "products",
            "orders",
            "order_items"
        ]

        data = {}

        connection = mysql_dal.connect()

        try:
            with connection.cursor(dictionary=True) as cursor:
                for table in tables:
                    cursor.execute(f"SELECT * FROM {table}")

                    data[table] = cursor.fetchall()

            return data

        finally:
            connection.close()


    def extract_mongodb(self) -> dict:
        collection_names = [
            "devices",
            "ride_sessions",
            "device_events"
        ]

        data = {}

        client = mongo_dal.connect()


        try:
            db = client[app_config.mongo_database]

            for collection in collection_names:
                data[collection] = list(
                    db[collection].find({}, {"_id":0})
                )
            return data
        
        finally:
            client.close()

extract = Extract()
