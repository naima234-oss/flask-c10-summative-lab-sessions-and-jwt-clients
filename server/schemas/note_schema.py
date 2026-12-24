
from marshmallow import Schema, fields, validate


class NoteSchema(Schema):
    title = fields.String(
        required=True,
        validate=validate.Length(min=1, max=150)
    )

    content = fields.String(
        required=True,
        validate=validate.Length(min=1)
    )


note_schema = NoteSchema()
