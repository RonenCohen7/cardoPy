from generators.customer_generator import generate_customers
from generators.category_generator import generate_categories
from generators.product_generator import generate_products
from generators.order_generator import generate_orders
from generators.device_generator import generate_devices
from generators.ride_session_generator import generate_ride_session
from generators.device_event_generator import generate_device_events

from etl.pipeline import pipeline


from service.customer_service import customer_service
from service.category_service import category_service
from service.product_service import product_service
from service.order_service import order_service
from utils.mongo_dal import mongo_dal
from service.device_service import device_service
from service.ride_session_service import ride_session_service
from service.device_event_service import device_event_service

from utils.app_config import app_config
from utils.mysql_dal import mysql_dal

def main() -> None:

    pipeline.run()

    # print(f"MySQL Database: {app_config.mysql_database}")
    # print(f"MongoDB Database: {app_config.mongo_database}")

    connection = mysql_dal.connect()

    
    try:
        if connection.is_connected():
            print("MYSQL connect successfully")
            print(f"Database: {connection.database}")
    finally:
        connection.close()




    mongo_client = mongo_dal.connect()
    try:
        mongo_client.admin.command("ping")

        print("MongoDB connect successfully")
        print(f"Database: {app_config.mongo_database}")

    finally:
        mongo_client.close()



    # sessions =generate_ride_session(10000)
    # inserted_sessions = ride_session_service.insert_ride_sessions(sessions)

    # devices = generate_devices(1500)
    # inserted_devices = device_service.insert_devices(devices)


    # customers = generate_customers(1000)
    # inserted = customer_service.insert_customers(customers)

    # categories = generate_categories()
    # inserted = category_service.insert_categories(categories)

    # products = generate_products()
    # inserted = product_service.insert_products(products)

    # orders, order_items = generate_orders(5000)
    # inserted_orders, inserted_items = order_service.insert_orders(
    #     orders,
    #     order_items
    # )



    # events = generate_device_events(30000)
    # inserted_events = device_event_service.insert_device_events(events)

    # print(f"Total products inserted: {inserted}")
    # print(f"Total Categories inserted: {inserted}")
    # print(f"Total customers: {len(customers)}")
    # print(f"Total orders inserted: {inserted_orders}")
    # print(f"Total order items inserted: {inserted_items}")
    # print(f"Total devices inserted: {inserted_devices}")
    # print(f"Total ride sessions inserted: {inserted_sessions}")
    # print(f"Total device events inserted: {inserted_events}")


if __name__ == "__main__":
    main()