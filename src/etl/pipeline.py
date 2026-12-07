import mysql

from etl.extract import extract

class Pipeline:

    def run(self) -> None:

        print("ETL Pipeline started")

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

pipeline = Pipeline()