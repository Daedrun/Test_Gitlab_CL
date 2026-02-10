import sys
import os
import pytest
from datetime import datetime, timedelta

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from app import create_app
from app.extensions import db as _db
from app.models import Client, Parking, ClientParking

@pytest.fixture(scope="session")
def app():
    """Создаем Flask app с тестовой БД"""
    app = create_app()
    app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
    )
    with app.app_context():
        _db.create_all()
        yield app
        _db.drop_all()

@pytest.fixture(scope="function", autouse=True)
def session(app):
    """Очистка базы после каждого теста"""
    with app.app_context():
        yield
        _db.session.remove()
        _db.drop_all()
        _db.create_all()


@pytest.fixture
def client(app):
    """Тестовый клиент Flask для запросов."""
    return app.test_client()


@pytest.fixture
def db():
    """БД для тестов."""
    return _db
