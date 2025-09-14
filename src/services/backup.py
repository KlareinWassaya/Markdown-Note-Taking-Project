"""Backup service, an example of accessing Dropbox and uploading notes to it"""

import json

import requests

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.config.settings import DROPBOX_TOKEN, DROPBOX_UPLOAD_URL
from src.repositories.note import NoteRepository


class DropboxService:
    def __init__(self, note_repo: NoteRepository):
        self.note_repo = note_repo
        self.token = DROPBOX_TOKEN

    def upload_note(self, note_id: int, owner_id: int):
        """Upload note to Dropbox"""
        note = self.note_repo.get_by_id(note_id, owner_id)
        if not note:
            raise ServiceCustomException("Note not found")

        content = note.content or ""
        filename = f"/note_{note.id}.md"

        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/octet-stream",
            "Dropbox-API-Arg": json.dumps(
                {
                    "path": filename,
                    "mode": "add",
                    "autorename": True,
                    "mute": False,
                }
            ),
        }

        response = requests.post(
            DROPBOX_UPLOAD_URL, headers=headers, data=content.encode("utf-8")
        )
        if response.status_code != 200:
            raise ServiceCustomException(f"Dropbox upload failed: {response.text}")

        return {
            "message": "Note uploaded to Dropbox successfully",
            "dropbox_response": response.json(),
        }
