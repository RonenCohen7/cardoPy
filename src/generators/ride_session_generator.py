import random
from datetime import datetime, timedelta
from faker import Faker


from models.ride_session_model import RideSessionModel

fake = Faker("en-US")
Faker.seed(42)
random.seed(42)

def generate_ride_session(quantity: int) -> list[RideSessionModel]:

    sessions = []

    for session_id in range(1, quantity +1):

        duration_minutes = random.randint(15, 360)

        started_at = fake.date_time_between(start_date="-1y", end_date="-6h")

        ended_at = started_at + timedelta(minutes=duration_minutes)


        connection_type = random.choice([
            "Bluetooth",
            "DMC",
            "Solo"
        ])

        if connection_type == "Solo":
            connected_devices = 0

        elif connection_type == "Bluetooth":
            connected_devices = random.randint(1,3)

        else:
            connected_devices = random.randint(1,14)

        battery_start = random.randint(40, 100)
        battery_consumption = random.randint(5, 35)
        battery_end = max(0, battery_start - battery_consumption)

        session = RideSessionModel(
            session_id=session_id,
            device_id=random.randint(1,1500),
            started_at=started_at,
            ended_at=ended_at,
            duration_minutes=duration_minutes,
            distance_km=round(
                (duration_minutes /60) * random.uniform(30, 100), 2
        ),
        
        country=fake.country(),
        connection_type=connection_type,
        connected_devices=connected_devices,
        battery_start=battery_start,
        battery_end=battery_end

        )

        sessions.append(session)

    return sessions
