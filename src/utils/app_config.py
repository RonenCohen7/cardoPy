import os
from dotenv import load_dotenv

load_dotenv()




class AppConfig:

    def __init__(self):
        # MySql
        self.mysql_host = os.getenv("MYSQL_HOST")
        self.mysql_port = int(os.getenv("MYSQL_PORT","3306"))
        self.mysql_user = os.getenv("MYSQL_USER")
        self.mysql_password = os.getenv("MYSQL_PASSWORD")
        self.mysql_database = os.getenv("MYSQL_DATABASE")



        # MongoDB
        self.mongo_uri = os.getenv("MONGO_URI")
        self.mongo_database = os.getenv("MONGO_DATABASE")



app_config = AppConfig()