from fastapi import Depends
from sqlalchemy.orm import Session

from src.common.db.connection import get_db
from src.repositories.history import HistoryRepository
from src.repositories.note import NoteRepository
from src.services.note import NoteService


def get_note_service(db: Session = Depends(get_db)):
    note_repo = NoteRepository(db)
    version_repo = HistoryRepository(db)

    return NoteService(note_repo=note_repo, version_repo=version_repo)
