from sqlalchemy.orm import Session

from src.models.note import Note
from src.models.note_tag import NoteTag


class NoteRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_my_all(self, owner_id: int, limit: int, offset: int):
        return (
            self.db.query(Note)
            .filter(Note.owner_id == owner_id, Note.is_deleted == False)
            .limit(limit)
            .offset(offset)
            .all()
        )

    def get_my_deleted(self, owner_id: int, offset: int, limit: int):
        return (
            self.db.query(Note)
            .filter(Note.owner_id == owner_id, Note.is_deleted == True)
            .limit(limit)
            .offset(offset)
            .all()
        )

    def get_all_notes(self, limit: int, offset: int):
        return (
            self.db.query(Note)
            .filter(Note.is_deleted == False)
            .limit(limit)
            .offset(offset)
            .all()
        )

    def get_by_id(self, note_id: int, owner_id: int):
        return (
            self.db.query(Note)
            .filter(Note.id == note_id, Note.owner_id == owner_id)
            .first()
        )

    def get_by_title(self, title: str, owner_id: int):
        return (
            self.db.query(Note)
            .filter(Note.title == title, Note.owner_id == owner_id)
            .first()
        )

    def get_by_folder(self, note_id, folder_id):
        return (
            self.db.query(Note)
            .filter(Note.id == note_id, Note.folder_id == folder_id)
            .first()
        )

    def get_notes_from_folder(
        self, folder_id: int, owner_id: int, limit: int, offset: int
    ):
        return (
            self.db.query(Note)
            .offset(offset)
            .limit(limit)
            .filter(Note.folder_id == folder_id, Note.owner_id == owner_id)
            .all()
        )

    def get_all_folder_notes(self, folder_id: int, owner_id: int):
        return (
            self.db.query(Note)
            .filter(Note.folder_id == folder_id, Note.owner_id == owner_id)
            .all()
        )

    def get_tag_notes(self, tag_id: int, owner_id: int, limit: int, offset: int):
        return (
            self.db.query(Note)
            .join(NoteTag, Note.id == NoteTag.note_id)
            .limit(limit)
            .offset(offset)
            .filter(
                Note.owner_id == owner_id,
                NoteTag.tag_id == tag_id,
                Note.is_deleted == False,
            )
            .all()
        )

    def create_note(self, note_data: dict, owner_id: int):
        new_note = Note(
            title=note_data["title"],
            owner_id=owner_id,
        )
        self.db.add(new_note)
        self.db.commit()
        self.db.refresh(new_note)

        return new_note

    def delete_note(self, note: Note):
        note.is_deleted = True
        self.db.commit()
        self.db.refresh(note)

        return True

    def restore_note(self, note: Note):
        note.is_deleted = False
        self.db.commit()
        self.db.refresh(note)

        return True

    def refresh_version_id(self, note: Note, version_id: int):
        note.current_version_id = version_id
        self.db.commit()
        self.db.refresh(note)

        return note

    def refresh_folder_id(self, note: Note, folder_id: int):
        note.folder_id = folder_id
        self.db.commit()
        self.db.refresh(note)

        return note
