from dataclasses import asdict

from models.ride_session_model import RideSessionModel
from utils.mongo_dal import mongo_dal
from utils.app_config import app_config


class RideSessionService:

    def insert_ride_sessions(

           self,
           sessions:list[RideSessionModel]
    ) -> int:

        documents = [
            asdict(session)
            for session in sessions
        ]

        client = mongo_dal.connect()

        try:

            db = client[app_config.mongo_database]

            collection = db["ride_sessions"]

            result = collection.insert_many(documents)

            return len(result.inserted_ids)

        finally:
            client.close()

ride_session_service = RideSessionService()