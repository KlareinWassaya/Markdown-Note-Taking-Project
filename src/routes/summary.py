from fastapi import APIRouter, Depends
from fastapi.responses import PlainTextResponse

from src.dependencies.auth import get_current_user
from src.dependencies.summary import get_summary_service
from src.services.summary import SummarizeService

router = APIRouter(
    prefix="/summary",
    tags=["Summary"],
)


@router.get("/", response_class=PlainTextResponse)
def summarize_note(
    note_id: int,
    current_user=Depends(get_current_user()),
    summary_service: SummarizeService = Depends(get_summary_service),
):
    try:
        return summary_service.summarize_note_by_id(note_id, current_user.id)
    except Exception:
        return {"message": "Summarization Failed"}
