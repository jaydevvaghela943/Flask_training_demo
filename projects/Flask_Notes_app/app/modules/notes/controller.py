
from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    session,
    abort
)

from app.common.decorators import login_required
from app.modules.notes.forms import NoteForm
from app.modules.notes.service import NoteService


class NoteController:

    @staticmethod
    @login_required
    def index():

        user_id = session["user_id"]

        notes = NoteService.get_user_notes(user_id)

        return render_template(
            "notes/index.html",
            notes=notes
        )

    @staticmethod
    @login_required
    def create():

        form = NoteForm()

        if form.validate_on_submit():

            try:

                NoteService.create_note(
                    user_id=session["user_id"],
                    title=form.title.data,
                    content=form.content.data
                )

                flash(
                    "Note created successfully!",
                    "success"
                )

                return redirect(url_for("notes.index"))

            except ValueError as error:

                flash(str(error), "danger")

        return render_template(
            "notes/create.html",
            form=form
        )

    @staticmethod
    @login_required
    def edit(note_id):

        user_id = session["user_id"]

        note = NoteService.get_note(
            note_id,
            user_id
        )

        if not note:
            abort(404)

        form = NoteForm(obj=note)

        if form.validate_on_submit():

            try:

                updated_note = NoteService.update_note(
                    note_id=note_id,
                    user_id=user_id,
                    title=form.title.data,
                    content=form.content.data
                )

                if not updated_note:
                    abort(404)

                flash(
                    "Note updated successfully!",
                    "success"
                )

                return redirect(url_for("notes.index"))

            except ValueError as error:

                flash(str(error), "danger")

        return render_template(
            "notes/edit.html",
            form=form,
            note=note
        )

    @staticmethod
    @login_required
    def delete(note_id):

        deleted = NoteService.delete_note(
            note_id=note_id,
            user_id=session["user_id"]
        )

        if not deleted:
            abort(404)

        flash(
            "Note deleted successfully!",
            "success"
        )

        return redirect(url_for("notes.index"))
