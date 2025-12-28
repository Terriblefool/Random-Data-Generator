from faker import Faker

from src.coreconfig import settings

fake = Faker(settings.faker_locale)


def generate_users(count: int) -> list[dict]:
    return [
        {
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
        }
        for _ in range(count)
    ]