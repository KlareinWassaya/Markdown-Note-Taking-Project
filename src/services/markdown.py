"""Markdown service for converting markdown syntax to plain text syntax"""

import markdown
from markdownify import markdownify as md

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.repositories.folder import FolderRepository
from src.repositories.note import NoteRepository


class MarkdownService:
    def __init__(self, note_repo: NoteRepository, folder_repo: FolderRepository):
        self.note_repo = note_repo
        self.folder_repo = folder_repo

    def convert_to_plain_text(self, markdown_text: str):
        """Convert markdown syntax to plain text syntax"""
        html = markdown.markdown(markdown_text)
        plain_text = md(html)
        return plain_text

    def format_note_to_plain_text(self, note_id: int, owner_id: int):
        """Generate a markdown syntax for a note and convert it to plain text syntax"""
        note = self.note_repo.get_by_id(note_id=note_id, owner_id=owner_id)
        if not note or note.is_deleted:
            raise ServiceCustomException("Note not found")
        formatted_note = f"#{note.title}\n{note.content}"

        plain_text = self.convert_to_plain_text(formatted_note)

        return plain_text

    def format_folder_to_plain_text(self, folder_id: int, owner_id: int):
        """
        Generate a markdown syntax for a folder and its content and convert it to plain text syntax
        """
        folder = self.folder_repo.get_folder(folder_id, owner_id)
        if not folder or folder.is_deleted:
            raise ServiceCustomException("Folder not found")
        notes = self.note_repo.get_notes_from_folder(folder_id, owner_id)
        formatted_folder = f"#{folder.title}\n"
        if not notes:
            formatted_folder += "EMPTY FOLDER"
        else:
            for note in notes:
                formatted_folder += f"- {note.title}\n{note.content}\n\n"

        plain_text = self.convert_to_plain_text(formatted_folder)

        return plain_text
