
import pytest

from app import create_app
from extensions import db
from models.user import User


@pytest.fixture
def app():
    app = create_app({
    "TESTING": True,
    "SQLALCHEMY_DATABASE_URI": "sqlite://",
    "SECRET_KEY": "test-secret-key",
})

    with app.app_context():
        db.create_all()
        user = User(username="naima")
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()

        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def test_signup(client):
    response = client.post(
        "/signup",
        json={
            "username": "newuser",
            "password": "password123",
            "password_confirmation": "password123",
        },
    )

    assert response.status_code == 201
    assert response.json["username"] == "newuser"
    assert "password_hash" not in response.json


def test_login_success(client):
    response = client.post(
        "/login",
        json={"username": "naima", "password": "password123"},
    )

    assert response.status_code == 200
    assert response.json["username"] == "naima"


def test_login_wrong_password(client):
    response = client.post(
        "/login",
        json={"username": "naima", "password": "wrongpassword"},
    )

    assert response.status_code == 401


def test_check_session_after_login(client):
    client.post(
        "/login",
        json={"username": "naima", "password": "password123"},
    )

    response = client.get("/check_session")

    assert response.status_code == 200
    assert response.json["username"] == "naima"


def test_logout(client):
    client.post(
        "/login",
        json={"username": "naima", "password": "password123"},
    )

    response = client.delete("/logout")

    assert response.status_code == 200
    assert response.json == {}

    session_response = client.get("/check_session")
    assert session_response.status_code == 200
    assert session_response.json == {}
