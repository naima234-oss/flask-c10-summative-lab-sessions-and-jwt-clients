
import pytest

from app import create_app
from extensions import db
from models.user import User
from models.note import Note


@pytest.fixture
def app():
    app = create_app({
    "TESTING": True,
    "SQLALCHEMY_DATABASE_URI": "sqlite://",
    "SECRET_KEY": "test-secret-key",
})

    with app.app_context():
        db.create_all()

        naima = User(username="naima")
        naima.set_password("password123")

        alex = User(username="alex")
        alex.set_password("password123")

        db.session.add_all([naima, alex])
        db.session.commit()

        note = Note(
            title="Naima's note",
            content="Private content",
            user_id=naima.id,
        )
        alex_note = Note(
            title="Alex's note",
            content="Alex's private content",
            user_id=alex.id,
        )

        db.session.add_all([note, alex_note])
        db.session.commit()

        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def login(client, username):
    return client.post(
        "/login",
        json={"username": username, "password": "password123"},
    )


def test_notes_require_login(client):
    response = client.get("/notes")

    assert response.status_code == 401


def test_create_note(client):
    login(client, "naima")

    response = client.post(
        "/notes",
        json={
            "title": "Study notes",
            "content": "Review Flask sessions",
        },
    )

    assert response.status_code == 201
    assert response.json["title"] == "Study notes"
    assert response.json["user_id"] == 1


def test_get_own_note(client):
    login(client, "naima")

    response = client.get("/notes/1")

    assert response.status_code == 200
    assert response.json["title"] == "Naima's note"


def test_cannot_access_another_users_note(client):
    login(client, "naima")

    response = client.get("/notes/2")

    assert response.status_code == 404
    assert response.json["error"] == "Note not found"


def test_update_own_note(client):
    login(client, "naima")

    response = client.patch(
        "/notes/1",
        json={"title": "Updated title"},
    )

    assert response.status_code == 200
    assert response.json["title"] == "Updated title"


def test_delete_own_note(client):
    login(client, "naima")

    response = client.delete("/notes/1")

    assert response.status_code == 200
    assert response.json == {}

    missing_response = client.get("/notes/1")
    assert missing_response.status_code == 404
