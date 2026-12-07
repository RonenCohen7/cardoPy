from dataclasses import asdict
from http import client
from pydoc import cli

from models.device_event_model import DeviceEventModel
from utils.mongo_dal import mongo_dal
from utils.app_config import app_config

class DeviceEventService:

    def insert_device_events(
            self,
            events: list[DeviceEventModel]
    ) -> int:

        documents = [
            asdict(event)
            for event in events
        ]

        client = mongo_dal.connect()

        try:
            db = client[app_config.mongo_database]

            collection = db["device_events"]

            result = collection.insert_many(documents)

            return len(result.inserted_ids)

        finally:
            client.close()

device_event_service = DeviceEventService()