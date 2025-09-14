from fastapi import APIRouter, Depends
from fastapi.responses import PlainTextResponse

from src.dependencies.auth import get_current_user
from src.dependencies.markdown import get_markdown_service
from src.services.markdown import MarkdownService

router = APIRouter(prefix="/plain", tags=["Plain Text"])


@router.get("/notes/{note_id}", response_class=PlainTextResponse)
def get_note_as_plain_text(
    note_id: int,
    markdown_service: MarkdownService = Depends(get_markdown_service),
    current_user=Depends(get_current_user),
):
    result = markdown_service.format_note_to_plain_text(note_id, current_user.id)
    return result


@router.get("/folder/{folder_id}", response_class=PlainTextResponse)
def get_folder_contents(
    folder_id: int,
    markdown_service: MarkdownService = Depends(get_markdown_service),
    current_user=Depends(get_current_user),
):
    return markdown_service.format_folder_to_plain_text(folder_id, current_user.id)
