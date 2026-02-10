import factory
from factory.fuzzy import FuzzyInteger
from faker import Faker
from app.models import Client, Parking
from app.extensions import db

fake = Faker()

class ClientFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Client
        sqlalchemy_session = db.session
        sqlalchemy_session_persistence = "flush"

    name = factory.Faker("first_name")
    surname = factory.Faker("last_name")
    credit_card = factory.LazyFunction(lambda: fake.credit_card_number() if fake.boolean() else None)
    car_number = factory.Faker("bothify", text="??###??")


class ParkingFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Parking
        sqlalchemy_session = db.session
        sqlalchemy_session_persistence = "flush"

    address = factory.Faker("address")
    opened = factory.LazyFunction(lambda: fake.boolean())
    count_places = FuzzyInteger(1, 50)
    count_available_places = factory.LazyAttribute(lambda o: o.count_places)
