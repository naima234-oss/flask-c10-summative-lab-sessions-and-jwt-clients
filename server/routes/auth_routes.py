
from flask import Blueprint, request, jsonify, session
from sqlalchemy.exc import IntegrityError
from models.user import User
from extensions import db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True) or {}

    username = data.get("username")
    password = data.get("password")
    password_confirmation = data.get("password_confirmation")

    if not all(
        isinstance(value, str) and value.strip()
        for value in (username, password, password_confirmation)
    ):
        return jsonify({"error": "All fields are required"}), 400

    username = username.strip()

    if len(username) > 80:
        return jsonify({"error": "Username is too long"}), 400

    if len(password) < 8:
        return jsonify({
            "error": "Password must be at least 8 characters"
        }), 400

    if password != password_confirmation:
        return jsonify({"error": "Passwords do not match"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"error": "Username already exists"}), 409

    user = User(username=username)
    user.set_password(password)

    db.session.add(user)

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Username already exists"}), 409

    session.clear()
    session["user_id"] = user.id

    return jsonify(user.to_dict()), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    username = data.get("username")
    password = data.get("password")

    if not isinstance(username, str) or not isinstance(password, str):
        return jsonify({"error": "Username and password are required"}), 400

    user = User.query.filter_by(username=username.strip()).first()

    if user is None or not user.check_password(password):
        return jsonify({"error": "Invalid username or password"}), 401

    session.clear()
    session["user_id"] = user.id

    return jsonify(user.to_dict()), 200


@auth_bp.route("/check_session", methods=["GET"])
def check_session():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({}), 200

    user = db.session.get(User, user_id)

    if user is None:
        session.clear()
        return jsonify({}), 200

    return jsonify(user.to_dict()), 200


@auth_bp.route("/logout", methods=["DELETE"])
def logout():
    session.clear()
    return jsonify({}), 200
