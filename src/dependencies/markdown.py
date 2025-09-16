from fastapi import Depends
from sqlalchemy.orm import Session

from src.common.db.connection import get_db
from src.repositories.folder import FolderRepository
from src.repositories.note import NoteRepository
from src.services.markdown import MarkdownService


def get_markdown_service(db: Session = Depends(get_db)):
    note_repo = NoteRepository(db)
    folder_repo = FolderRepository(db)

    return MarkdownService(note_repo=note_repo, folder_repo=folder_repo)
