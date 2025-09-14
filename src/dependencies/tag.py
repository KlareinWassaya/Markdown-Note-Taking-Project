from fastapi import Depends
from sqlalchemy.orm import Session

from src.common.db.connection import get_db
from src.dependencies.note import get_note_service
from src.repositories.tag import TagRepository
from src.services.note import NoteService
from src.services.tag import TagService


def get_tag_service(
    db: Session = Depends(get_db), note_service: NoteService = Depends(get_note_service)
):
    repo = TagRepository(db)

    return TagService(repo, note_service)
