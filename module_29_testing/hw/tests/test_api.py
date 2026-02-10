import pytest
from app.models import Client, Parking
from tests.factories import ClientFactory, ParkingFactory

@pytest.mark.parametrize("url", ["/clients"])
def test_get_endpoints(client, db, url):
    # создаем объект заранее
    client_obj = ClientFactory()
    db.session.add(client_obj)
    db.session.commit()

    response = client.get(url)
    assert response.status_code == 200

def test_create_client(client):
    response = client.post(
        "/clients",
        json={
            "name": "Petr",
            "surname": "Petrov",
            "credit_card": "9999",
            "car_number": "B777BB"
        }
    )
    assert response.status_code == 201
    assert "id" in response.json

def test_create_parking(client):
    response = client.post(
        "/parkings",
        json={
            "address": "New parking",
            "count_places": 5,
            "opened": True
        }
    )
    assert response.status_code == 201
    assert "id" in response.json

@pytest.mark.parking
def test_enter_parking(client, db):

    client_obj = ClientFactory()
    parking_obj = ParkingFactory(opened=True, count_places=5, count_available_places=5)
    db.session.add_all([client_obj, parking_obj])
    db.session.commit()

    response = client.post(
        "/client_parkings",
        json={
            "client_id": client_obj.id,
            "parking_id": parking_obj.id
        }
    )
    assert response.status_code == 201
    assert response.json["status"] == "entered"

@pytest.mark.parking
def test_exit_parking(client, db):
    client_obj = ClientFactory()
    parking_obj = ParkingFactory(opened=True, count_places=5, count_available_places=5)
    db.session.add_all([client_obj, parking_obj])
    db.session.commit()

    enter_resp = client.post(
        "/client_parkings",
        json={
            "client_id": client_obj.id,
            "parking_id": parking_obj.id
        }
    )
    assert enter_resp.status_code == 201

    exit_resp = client.delete(
        "/client_parkings",
        json={
            "client_id": client_obj.id,
            "parking_id": parking_obj.id
        }
    )
    assert exit_resp.status_code == 200
    assert exit_resp.json["status"] == "exited"
    assert exit_resp.json["parking_time_min"] >= 0
    assert exit_resp.json["amount"] >= 0


def test_create_parking_with_factory(client, db):
    count_before = Parking.query.count()
    new_parking = ParkingFactory()
    db.session.add(new_parking)
    db.session.commit()

    assert Parking.query.count() == count_before + 1


def test_create_client_with_factory(client, db):
    count_before = Client.query.count()
    new_client = ClientFactory()
    db.session.add(new_client)
    db.session.commit()

    assert Client.query.count() == count_before + 1
