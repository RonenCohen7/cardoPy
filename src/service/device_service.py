import collections
from dataclasses import asdict, dataclass
from unittest import result

from models.device_model import DeviceModel
from utils.mongo_dal import mongo_dal
from utils.app_config import app_config


class DeviceService:

    def insert_devices(
            self,
            devices: list[DeviceModel]
    ) -> int:

        documents = [
            asdict(device) # from data class to dictionary
            for device in devices
        ]

        client = mongo_dal.connect()


        try:
            db = client[app_config.mongo_database]

            collection = db["devices"]

            result = collection.insert_many(documents)

            return len(result.inserted_ids)

        finally:
            client.close()


device_service = DeviceService()

