
from app import app
from extensions import db
from models.user import User
from models.note import Note
from faker import Faker

fake = Faker()


def seed_data():
    with app.app_context():
        db.create_all()

        # Remove old sample data so the script can be rerun.
        Note.query.delete()
        User.query.delete()
        db.session.commit()

        user1 = User(username="naima")
        user1.set_password("password123")

        user2 = User(username="alex")
        user2.set_password("password123")

        db.session.add_all([user1, user2])
        db.session.commit()

        for user in [user1, user2]:
            for _ in range(5):
                note = Note(
                    title=fake.sentence(nb_words=4).rstrip("."),
                    content=fake.paragraph(),
                    user_id=user.id
                )
                db.session.add(note)

        db.session.commit()
        print("Seed data created successfully.")


if __name__ == "__main__":
    seed_data()
