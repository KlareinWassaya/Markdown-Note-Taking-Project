"""Tag Service for executing CRUD operations"""

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.models.note_tag import NoteTag
from src.models.tag import Tag
from src.repositories.tag import TagRepository
from src.services.note import NoteService


class TagService:
    def __init__(self, tag_repo: TagRepository, note_service: NoteService):
        self.tag_repo = tag_repo
        self.note_service = note_service

    def get_tags(self):
        """Retrieve all tags from the database"""
        tags = self.tag_repo.get_tags()
        if not tags:
            raise ServiceCustomException("No tags found")
        return tags

    def create_tag(self, data):
        """Create record for new tag in the database"""
        tag = Tag(**data)
        return self.tag_repo.create_tag(tag)

    def add_tag_to_note(self, note_tag, owner_id):
        """Assign a tag to a note"""
        note = self.note_service.get_note_by_id(note_tag["note_id"], owner_id)
        if not note or note.is_deleted:
            raise ServiceCustomException("Cannot assign tag, note not found")
        new_note_tag = NoteTag(**note_tag)
        if self.tag_repo.add_tag_to_note(new_note_tag):
            return {"message": "Tag assigned successfully"}
        else:
            raise ServiceCustomException("Assigning process failed")

    def delete_tag_from_note(self, note_id, tag_id, owner_id):
        """Delete an assigned tag from a note"""
        note = self.note_service.get_note_by_id(note_id, owner_id)
        if not note or note.is_deleted:
            raise ServiceCustomException("Note not found")
        note_tag = self.tag_repo.get_tag_by_note(note_id, tag_id)
        if not note_tag:
            raise ServiceCustomException("Tag not assigned to the note")

        return self.tag_repo.delete_tag_from_note(note_tag)

    def get_note_tags(self, note_id, owner_id):
        """Return all tags assigned to a specific note"""
        return self.tag_repo.get_note_tags(note_id, owner_id)

    def get_tag_notes(self, tag_id, owner_id):
        """Return all notes assigned with a specific tag"""
        return self.note_service.get_tag_notes(tag_id, owner_id)
