from enum import unique

import mysql
from etl.transform import transform
from etl.extract import extract

class Pipeline:

    def run(self) -> None:

        print("ETL Pipeline started")

        # Extract Data
        mysql_data = extract.extract_mysql()
        mongo_data = extract.extract_mongodb()

        print("\nMySql Extract: ")

        for table, record in mysql_data.items():
            print(f"{table}: {len(record)}")

        print("\nMongoDB Extract: ")
        for collection, documents in mongo_data.items():
            print(f"{collection}: {len(documents)}")


        total_mysql = sum(
            len(records) for records in mysql_data.values()
        )

        total_mongo = sum(
            len(documents) for documents in mongo_data.values()
        )

        print(f"\nTotal MySql records: {total_mysql}")
        print(f"Total MongoDB documents: {total_mongo}")
        print(f"Total extract records: {total_mysql + total_mongo}")

        print("\nExtract completed successfully")

        #Transform 
        print("\nTransform started")

        devices = mongo_data["devices"]

        unique_devices = transform.deduplicate_devices(devices)

        print(f"Devices before transform: {len(devices)}")
        print(f"Devices after transform: {len(unique_devices)}")
        print(f"Duplicates removed: {len(devices) - len(unique_devices)}")

        print("Transform completed successfully")


        #Valid Orders
        orders = mysql_data["orders"]
        customers = mysql_data["customers"]

        valid_orders, reject_orders = transform.validate_orders(
            orders,
            customers
        )

        print("\nOrder Validation:")
        print(f"Total orders: {len(orders)}")
        print(f"Valid Order: {len(valid_orders)}")
        print(f"Rejected Order: {len(reject_orders)}")



        #Order items Validation
        order_items = mysql_data["order_items"]

        valid_items, rejected_items = transform.validate_order_items(
            order_items,
            valid_orders
        )

        print("\nOrder Items Validation: ")
        print(f"Total order items: {len(order_items)}")
        print(f"Valid order items: {len(valid_items)}")
        print(f"Rejected order items: {len(rejected_items)}")




        #Prepare transformed data
        clean_data = {
            "customers": mysql_data["customers"],
            "categories": mysql_data["categories"],
            "products": mysql_data["products"],
            "orders": valid_orders,
            "order_items": valid_items,
            "devices": unique_devices,
            "ride_sessions": mongo_data["ride_sessions"],
            "device_events": mongo_data["device_events"]
        }

        rejected_data = {
            "orders": reject_orders,
            "order_items": rejected_items
        }

        total_clean = sum(len(records) for records in clean_data.values())
        total_rejected = sum(len(records) for records in rejected_data.values())

        print("\nTransform Summary:")
        print(f"Total clean records: {total_clean}")
        print(f"Total rejected records: {total_rejected}")
        print(f"Total duplicates removed: {len(devices) - len(unique_devices)}")


        print("\nTransform completed successfully")



pipeline = Pipeline()