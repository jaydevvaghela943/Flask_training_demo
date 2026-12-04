
from app.extensions import db
from app.modules.notes.model import Note


class NoteRepository:

    @staticmethod
    def get_all_by_user(user_id):

        return (
            Note.query
            .filter_by(user_id=user_id)
            .order_by(Note.updated_at.desc())
            .all()
        )

    @staticmethod
    def get_by_id_and_user(note_id, user_id):

        return Note.query.filter_by(
            id=note_id,
            user_id=user_id
        ).first()

    @staticmethod
    def create(note):

        db.session.add(note)
        db.session.commit()

        return note

    @staticmethod
    def update():

        db.session.commit()

    @staticmethod
    def delete(note):

        db.session.delete(note)
        db.session.commit()
