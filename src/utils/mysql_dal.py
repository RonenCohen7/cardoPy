import mysql
import mysql.connector
from utils.app_config import app_config


class MySQLDAL:

    def connect(self):
        connection = mysql.connector.connect(
            host=app_config.mysql_host,
            port=app_config.mysql_port,
            user=app_config.mysql_user,
            password=app_config.mysql_password,
            database=app_config.mysql_database
        )

        return connection

mysql_dal = MySQLDAL()