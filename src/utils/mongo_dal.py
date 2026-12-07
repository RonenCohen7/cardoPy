from pymongo import MongoClient
from utils.app_config import app_config


class MongoDAL:

    def connect(self) -> MongoClient:

        return MongoClient(
            app_config.mongo_uri
        )


mongo_dal = MongoDAL()