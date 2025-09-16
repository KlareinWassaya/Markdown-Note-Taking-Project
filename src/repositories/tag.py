from sqlalchemy.orm import Session

from src.models.note import Note
from src.models.note_tag import NoteTag
from src.models.tag import Tag


class TagRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_tags(self, limit: int, offset: int, owner_id: int):
        return (
            self.db.query(Tag)
            .filter(Tag.owner_id == owner_id)
            .offset(offset)
            .limit(limit)
            .all()
        )

    def get_tag(self, tag_id: int):
        return self.db.query(Tag).filter(Tag.id == tag_id).first()

    def get_tag_by_note(self, note_id: int, tag_id: int):
        return (
            self.db.query(NoteTag)
            .filter(NoteTag.note_id == note_id, NoteTag.tag_id == tag_id)
            .first()
        )

    def create_tag(self, tag: Tag):
        self.db.add(tag)
        self.db.commit()
        self.db.refresh(tag)
        return tag

    def add_tag_to_note(self, new_note_tag: dict):
        self.db.add(new_note_tag)
        self.db.commit()
        self.db.refresh(new_note_tag)
        return True

    def delete_tag_from_note(self, note_tag: NoteTag):
        self.db.delete(note_tag)
        self.db.commit()
        return True

    def get_note_tags(self, note_id: int, owner_id: int, limit: int, offset: int):
        return (
            self.db.query(Tag)
            .join(NoteTag, Tag.id == NoteTag.tag_id)
            .join(Note, Note.id == NoteTag.note_id)
            .limit(limit)
            .offset(offset)
            .filter(
                Note.id == note_id, Note.owner_id == owner_id, Note.is_deleted == False
            )
            .all()
        )
