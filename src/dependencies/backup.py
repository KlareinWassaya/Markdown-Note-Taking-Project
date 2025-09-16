from fastapi import Depends
from sqlalchemy.orm import Session

from src.common.db.connection import get_db
from src.repositories.note import NoteRepository
from src.services.backup import DropboxService


def get_backup_service(db: Session = Depends(get_db)):
    note_repo = NoteRepository(db)

    return DropboxService(note_repo=note_repo)
