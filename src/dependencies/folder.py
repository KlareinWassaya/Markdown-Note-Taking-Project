from fastapi import Depends
from sqlalchemy.orm import Session

from src.common.db.connection import get_db
from src.dependencies.note import get_note_service
from src.repositories.folder import FolderRepository
from src.services.folder import FolderService
from src.services.note import NoteService


def get_folder_service(
    db: Session = Depends(get_db), note_service: NoteService = Depends(get_note_service)
):
    repo = FolderRepository(db)

    return FolderService(repo, note_service)
