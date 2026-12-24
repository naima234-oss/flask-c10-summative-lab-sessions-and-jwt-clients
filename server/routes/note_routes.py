
from functools import wraps

from flask import Blueprint, request, jsonify, session
from marshmallow import ValidationError

from extensions import db
from models.note import Note
from schemas.note_schema import note_schema

notes_bp = Blueprint("notes", __name__)


def login_required(function):
    @wraps(function)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return jsonify({"error": "Authentication required"}), 401

        return function(*args, **kwargs)

    return decorated_function


def get_owned_note(note_id):
    return Note.query.filter_by(
        id=note_id,
        user_id=session["user_id"]
    ).first()


@notes_bp.route("/notes", methods=["GET"])
@login_required
def get_notes():
    try:
        page = request.args.get("page", default=1, type=int)
        per_page = request.args.get("per_page", default=10, type=int)

        if page < 1 or per_page < 1 or per_page > 100:
            return jsonify({
                "error": "Invalid pagination values"
            }), 400

        pagination = (
            Note.query
            .filter_by(user_id=session["user_id"])
            .order_by(Note.id.desc())
            .paginate(
                page=page,
                per_page=per_page,
                error_out=False
            )
        )

        return jsonify({
            "notes": [note.to_dict() for note in pagination.items],
            "page": pagination.page,
            "per_page": pagination.per_page,
            "total": pagination.total,
            "pages": pagination.pages
        }), 200

    except Exception:
        db.session.rollback()
        return jsonify({"error": "Could not retrieve notes"}), 500


@notes_bp.route("/notes", methods=["POST"])
@login_required
def create_note():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required"}), 400

    try:
        validated_data = note_schema.load(data)
    except ValidationError as error:
        return jsonify({"errors": error.messages}), 400

    note = Note(
        title=validated_data["title"],
        content=validated_data["content"],
        user_id=session["user_id"]
    )

    db.session.add(note)
    db.session.commit()

    return jsonify(note.to_dict()), 201


@notes_bp.route("/notes/<int:note_id>", methods=["GET"])
@login_required
def get_note(note_id):
    note = get_owned_note(note_id)

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    return jsonify(note.to_dict()), 200


@notes_bp.route("/notes/<int:note_id>", methods=["PATCH"])
@login_required
def update_note(note_id):
    note = get_owned_note(note_id)

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({"error": "A JSON object is required"}), 400

    try:
        validated_data = note_schema.load(data, partial=True)
    except ValidationError as error:
        return jsonify({"errors": error.messages}), 400

    for key, value in validated_data.items():
        setattr(note, key, value)

    db.session.commit()

    return jsonify(note.to_dict()), 200


@notes_bp.route("/notes/<int:note_id>", methods=["DELETE"])
@login_required
def delete_note(note_id):
    note = get_owned_note(note_id)

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    db.session.delete(note)
    db.session.commit()

    return jsonify({}), 200
