import random
from faker import Faker

from models.device_model import DeviceModel

fake = Faker("en_US")
Faker.seed(42)
random.seed(42)


def generate_devices(quantity: int) -> list[DeviceModel]:

    devices = [] 

    for device_id in range(1, quantity + 1):
        registered_at = fake.date_time_between(start_date="-1y", end_date="now")

        device = DeviceModel(
            device_id=device_id,
            customer_id=random.randint(1,1000),
            product_id=random.randint(1,9),
            serial_number=f"CARD-{device_id:08d}",
            firmware_version=random.choice([
                "2.0.0",
                "2.1.0",
                "3.0.0",
                "3.1.0",
                "4.0.0"
            ]),
            registered_at=registered_at,
            last_connect_at=fake.date_time_between(start_date=registered_at, end_date="now"),
            is_active=random.random() < 0.9
        )

        devices.append(device)

    return devices