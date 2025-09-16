"""Summarization service for sending note to an external API and get its summary"""

from src.dependencies.external_api import GroqClient
from src.services.note import NoteService


class SummarizeService:
    def __init__(self, groq_client: GroqClient, note_service: NoteService):
        self.groq_client = groq_client
        self.note_service = note_service

    def summarize_note_by_id(self, note_id: int, user_id: int):
        """Return a summary of a note owned by a logged in user"""
        note = self.note_service.get_note_by_id(note_id, user_id)
        if not note.current_version or not note.current_version.content:
            return "No content to summarize"

        text_to_summarize = note.current_version.content

        result = self.groq_client.summarize_text(text_to_summarize)
        summary_text = result["choices"][0]["message"]["content"]

        return summary_text
