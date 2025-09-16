"""Folder service for executing CRUD operations"""

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.models.folder import Folder
from src.repositories.folder import FolderRepository
from src.services.note import NoteService


class FolderService:
    def __init__(self, folder_repo: FolderRepository, note_service: NoteService):
        self.folder_repo = folder_repo
        self.note_service = note_service

    def get_folders(self, owner_id: int, limit: int, offset: int):
        """Return all folders owned by a specific user"""
        folders = self.folder_repo.get_folders(owner_id, limit=limit, offset=offset)
        if not folders:
            raise ServiceCustomException("No folders found")
        return folders

    def get_folder(self, folder_id: int, owner_id: int):
        """Return a folder by it id"""
        folder = self.folder_repo.get_folder(folder_id, owner_id)
        if not folder or folder.is_deleted:
            raise ServiceCustomException("Folder not found")
        return folder

    def create_folder(self, data: dict, owner_id: int):
        """Create a new folder for a specific user"""
        folder = self.folder_repo.get_folder_by_title(data["title"], owner_id)
        if folder:
            raise ServiceCustomException(
                f"Folder with title ({data['title']}) already exists"
            )
        folder = Folder(**data, user_id=owner_id)
        return self.folder_repo.create_folder(folder)

    def put_note_in_folder(self, note_id: int, folder_id: int, owner_id: int):
        """Put a note in a specific folder"""
        note = self.note_service.get_note_by_id(note_id, owner_id)
        folder = self.get_folder(folder_id, owner_id)
        if self.note_service.put_note_in_folder(note_id, folder_id, owner_id):
            return {
                "message": f"Note '{note.title}' added to folder '{folder.title}' successfully"
            }
        else:
            raise ServiceCustomException(
                f"Failed to add note ({note.id}) in folder ({folder.id})"
            )

    def delete_folder(self, folder_id: int, owner_id: int):
        """Soft delete a folder"""
        self.get_folder(folder_id, owner_id)
        deleted, notes = self.note_service.delete_notes_from_folder(folder_id, owner_id)
        self.folder_repo.delete_folder(folder_id)
        return {"message": f"Folder deleted successfully. {notes} notes deleted"}

    def view_notes_from_folder(
        self, folder_id: int, owner_id: int, limit: int, offset: int
    ):
        """Return all notes from a folder"""
        return self.note_service.get_folder_notes(
            folder_id, owner_id, limit=limit, offset=offset
        )
