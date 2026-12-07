import random
from faker import Faker
from models.device_event_model import DeviceEventModel

fake = Faker("en_US")
Faker.seed(42)
random.seed(42)

def generate_device_events(quantity: int) -> list[DeviceEventModel]:

    events = []

    event_types = [
        ("device_connected", "INFO", "Device connected successfully"),
        ("device_disconnected", "INFO", "Device disconnected"),
        ("firmware_updated", "INFO", "Firmware updated successfully"),
        ("charging_started", "INFO", "Battery charging started"),
        ("charging_completed", "INFO", "Battery fully charged"),
        ("low_battery", "WARNING", "Battery level is low"),
        ("connection_lost", "WARNING", "Connection unexpectedly lost"),
        ("firmware_update_failed", "ERROR", "Firmware update failed"),
        ("device_error", "ERROR", "Internal device error")
    ]

    weights = [25, 25, 10, 10, 10, 8, 7, 3, 2]

    for event_id in range(1, quantity +1):
        event_type, severity, message = random.choices(
            event_types,
            weights=weights,
            k=1
        )[0]

        if event_type == "low_battery":
            battery_level = random.randint(1, 15)

        elif event_type == "charging_completed":
            battery_level = 100
        else:
            battery_level = random.randint(0, 100)

        event = DeviceEventModel(
            event_id=event_id,
            device_id=random.randint(1, 1500),
            event_type=event_type,
            event_timestamp=fake.date_time_between(
                start_date="-1y",
                end_date="now"
            ),
            firmware_version=random.choice([
                "2.0.0",
                "2.1.0",
                "3.0.0",
                "3.1.0",
                "4.0.0"
            ]),
            battery_level=battery_level,
            severity=severity,
            message=message
        )

        events.append(event)

    return events