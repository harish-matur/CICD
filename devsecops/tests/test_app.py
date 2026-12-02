
import pytest

from app import app, employees


@pytest.fixture
def client():
    app.config["TESTING"] = True

    employees.clear()
    employees.update({
        1: {
            "name": "John",
            "department": "DevOps"
        },
        2: {
            "name": "David",
            "department": "Engineering"
        }
    })

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["status"] == "running"


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_employees(client):
    response = client.get("/employees")

    assert response.status_code == 200
    assert len(response.json) == 2


def test_get_employee(client):
    response = client.get("/employees/1")

    assert response.status_code == 200
    assert response.json["name"] == "John"


def test_employee_not_found(client):
    response = client.get("/employees/999")

    assert response.status_code == 404


def test_create_employee(client):
    response = client.post(
        "/employees",
        json={
            "name": "Alex",
            "department": "Security"
        }
    )

    assert response.status_code == 201
    assert response.json["employee_id"] == 3


def test_create_employee_invalid_data(client):
    response = client.post(
        "/employees",
        json={"name": "Alex"}
    )

    assert response.status_code == 400


def test_create_employee_invalid_type(client):
    response = client.post(
        "/employees",
        json={
            "name": 123,
            "department": "Security"
        }
    )

    assert response.status_code == 400


def test_update_employee(client):
    response = client.put(
        "/employees/1",
        json={
            "name": "John",
            "department": "Platform Engineering"
        }
    )

    assert response.status_code == 200

    response = client.get("/employees/1")

    assert response.json["department"] == "Platform Engineering"


def test_update_employee_not_found(client):
    response = client.put(
        "/employees/999",
        json={
            "name": "Alex",
            "department": "Security"
        }
    )

    assert response.status_code == 404


def test_update_employee_invalid_data(client):
    response = client.put(
        "/employees/1",
        json={"name": ""}
    )

    assert response.status_code == 400


def test_delete_employee(client):
    response = client.delete("/employees/1")

    assert response.status_code == 200

    response = client.get("/employees/1")

    assert response.status_code == 404


def test_delete_employee_not_found(client):
    response = client.delete("/employees/999")

    assert response.status_code == 404
