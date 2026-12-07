
from faker import Faker
from models.customer_model import CustomerModel

fake = Faker("en_US")
Faker.seed(42)

def generate_customers(quantity: int) -> list[CustomerModel]:
    customers = []

    for customer_id in range(1, quantity +1):

        customer = CustomerModel(
            customer_id=customer_id,
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            email=fake.unique.email(),
            phone=fake.phone_number(),
            country=fake.country(),
            created_at=fake.date_time_between(start_date="-2y", end_date="now")
        )

        customers.append(customer)

    return customers