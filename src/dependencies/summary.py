from fastapi import Depends

from src.dependencies.external_api import GroqClient
from src.dependencies.note import get_note_service
from src.services.note import NoteService
from src.services.summary import SummarizeService


def get_summary_service(note_service: NoteService = Depends(get_note_service)):
    groq_client = GroqClient()

    return SummarizeService(groq_client, note_service)
