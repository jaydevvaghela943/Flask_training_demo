
from app.modules.notes.model import Note
from app.modules.notes.repository import NoteRepository


class NoteService:

    @staticmethod
    def get_user_notes(user_id):

        return NoteRepository.get_all_by_user(user_id)

    @staticmethod
    def get_note(note_id, user_id):

        return NoteRepository.get_by_id_and_user(
            note_id,
            user_id
        )

    @staticmethod
    def create_note(user_id, title, content):

        title = (title or "").strip()
        content = (content or "").strip()

        if not title:
            raise ValueError("Note title is required")

        if len(title) < 2 or len(title) > 200:
            raise ValueError("Title must be between 2 and 200 characters")

        if not content:
            raise ValueError("Note content is required")

        if len(content) > 50000:
            raise ValueError("Content cannot exceed 50000 characters")

        note = Note(
            user_id=user_id,
            title=title,
            content=content
        )

        return NoteRepository.create(note)

    @staticmethod
    def update_note(note_id, user_id, title, content):

        note = NoteRepository.get_by_id_and_user(
            note_id,
            user_id
        )

        if not note:
            return None

        title = (title or "").strip()
        content = (content or "").strip()

        if not title:
            raise ValueError("Note title is required")

        if len(title) < 2 or len(title) > 200:
            raise ValueError("Title must be between 2 and 200 characters")

        if not content:
            raise ValueError("Note content is required")

        if len(content) > 50000:
            raise ValueError("Content cannot exceed 50000 characters")

        note.title = title
        note.content = content

        NoteRepository.update()

        return note

    @staticmethod
    def delete_note(note_id, user_id):

        note = NoteRepository.get_by_id_and_user(
            note_id,
            user_id
        )

        if not note:
            return False

        NoteRepository.delete(note)

        return True
