
from flask import Blueprint

from app.modules.notes.controller import NoteController


notes_bp = Blueprint(
    "notes",
    __name__
)


notes_bp.add_url_rule(
    "/",
    view_func=NoteController.index,
    methods=["GET"]
)

notes_bp.add_url_rule(
    "/create",
    view_func=NoteController.create,
    methods=["GET", "POST"]
)

notes_bp.add_url_rule(
    "/<int:note_id>/edit",
    view_func=NoteController.edit,
    methods=["GET", "POST"]
)

notes_bp.add_url_rule(
    "/<int:note_id>/delete",
    view_func=NoteController.delete,
    methods=["POST"]
)
