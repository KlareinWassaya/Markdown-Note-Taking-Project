"""Note service for executing CRUD operations"""

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.repositories.history import HistoryRepository
from src.repositories.note import NoteRepository


class NoteService:
    def __init__(self, note_repo: NoteRepository, version_repo: HistoryRepository):
        self.note_repo = note_repo
        self.version_repo = version_repo

    def get_all(self, owner_id: int, offset: int, limit: int):
        """Retrieve all notes owned by a specific user"""
        notes = self.note_repo.get_my_all(owner_id=owner_id, limit=limit, offset=offset)
        return notes

    def get_deleted_notes(self, owner_id: int, offset: int, limit: int):
        """Retrieve all soft-deleted notes of a specific user"""
        notes = self.note_repo.get_my_deleted(owner_id, limit=limit, offset=offset)
        return notes

    def get_all_notes(self, limit: int, offset: int):
        """Admin only operation. Retrieve all notes stored in the database"""
        return self.note_repo.get_all_notes(limit=limit, offset=offset)

    def get_note_by_id(self, note_id: int, owner_id: int):
        """Retrieve a note by its id"""
        note = self.note_repo.get_by_id(note_id, owner_id)
        if not note or note.is_deleted:
            raise ServiceCustomException("Note not found")
        return note

    def get_note_versions(self, note_id: int, owner_id: int, limit: int, offset: int):
        """Retrieve all revisions of a specific note"""
        note = self.get_note_by_id(note_id, owner_id)
        return self.version_repo.get_all_versions(note_id, limit=limit, offset=offset)

    def get_tag_notes(self, tag_id: int, owner_id: int, limit: int, offset: int):
        """Retrieve all notes assigned with a specific tag"""
        return self.note_repo.get_tag_notes(
            tag_id, owner_id, limit=limit, offset=offset
        )

    def create_note(self, note_data: dict, owner_id: int):
        """
        Create a new record for a new note in the database along with creating a new revision for it
        """
        note = self.note_repo.get_by_title(note_data["title"], owner_id)
        if note:
            raise ServiceCustomException(
                f"Note with title ({note_data['title']}) already exists"
            )
        new_note = self.note_repo.create_note(note_data, owner_id)
        new_version = self.version_repo.create_version(note_data, new_note.id)
        return self.note_repo.refresh_version_id(new_note, new_version.id)

    def delete_note(self, note_id: int, owner_id: int):
        """Soft delete a note by its id"""
        note = self.get_note_by_id(note_id, owner_id)
        return self.note_repo.delete_note(note)

    def get_folder_notes(self, folder_id: int, owner_id: int, offset: int, limit: int):
        """Return all notes stored in a specific folder"""
        return self.note_repo.get_notes_from_folder(
            folder_id, owner_id, limit=limit, offset=offset
        )

    def delete_notes_from_folder(self, folder_id: int, owner_id: int, limit: int):
        """Delete all notes from a specific folder"""
        notes = self.note_repo.get_all_folder_notes(folder_id, owner_id)
        for note in notes:
            self.remove_note_from_folder(note.id, folder_id, owner_id)
            self.delete_note(note.id, owner_id)
        return True, len(notes)

    def remove_note_from_folder(self, note_id: int, folder_id: int, owner_id: int):
        """Delete a note from a folder"""
        self.get_note_by_id(note_id, owner_id)
        note = self.note_repo.get_by_folder(note_id, folder_id)
        return self.note_repo.refresh_folder_id(note, None)

    def check_deleted_notes(self, note_id: int, owner_id: int):
        """Check if the note is deleted"""
        note = self.note_repo.get_by_id(note_id, owner_id)
        if not note:
            raise ServiceCustomException("Note not found.")
        if not note.is_deleted:
            raise ServiceCustomException("Note already exists.")
        return note

    def restore_note(self, note_id: int, owner_id: int):
        """Restore a soft-deleted note"""
        note = self.check_deleted_notes(note_id, owner_id)
        return self.note_repo.restore_note(note)

    def update_note(self, new_data: dict, owner_id: int):
        """Create a new revision for a note"""
        note = self.get_note_by_id(new_data["id"], owner_id)
        new_version = self.version_repo.create_version(new_data, new_data["id"])
        return self.note_repo.refresh_version_id(note, new_version.id)

    def restore_version(self, note_id: int, version_id: int, owner_id: int):
        """Restore a specific revision of a note by creating a new revision with the same content"""
        note = self.get_note_by_id(note_id, owner_id)
        version = self.version_repo.get_version(version_id, note_id)
        restored_version = self.version_repo.create_version(
            {"content": version.content}, note_id
        )
        return self.note_repo.refresh_version_id(note, restored_version.id)

    def put_note_in_folder(self, note_id: int, folder_id: int, owner_id: int):
        """Store a note in a folder"""
        note = self.get_note_by_id(note_id, owner_id)
        return self.note_repo.refresh_folder_id(note, folder_id)
