
from flask import Flask, jsonify
from config import Config
from extensions import db, migrate, bcrypt


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)

    from models.user import User
    from models.note import Note
    from routes.auth_routes import auth_bp
    from routes.note_routes import notes_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(notes_bp)

    @app.route("/")
    def index():
        return jsonify({"message": "Productivity Tool API is running"}), 200

    return app


app = create_app()


if __name__ == "__main__":
    app.run(port=5555, debug=True)
