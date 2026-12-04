
from flask_wtf import FlaskForm

from wtforms import (
    StringField,
    TextAreaField,
    SubmitField
)

from wtforms.validators import (
    DataRequired,
    Length
)


class NoteForm(FlaskForm):

    title = StringField(
        "Note Title",
        validators=[
            DataRequired(message="Title is required"),
            Length(
                min=2,
                max=200,
                message="Title must be between 2 and 200 characters"
            )
        ]
    )

    content = TextAreaField(
        "Note Content",
        validators=[
            DataRequired(message="Content is required"),
            Length(
                max=50000,
                message="Content cannot exceed 50000 characters"
            )
        ]
    )

    submit = SubmitField("Save Note")
