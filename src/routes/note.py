from fastapi import APIRouter, Depends, Request
from fastapi.responses import PlainTextResponse

from src.dependencies.auth import get_current_user
from src.dependencies.note import get_note_service
from src.dependencies.markdown import get_markdown_service
from src.schemas.note import HistoryGet, NoteCreate, NoteGet, NoteUpdate, NoteRead
from src.services.note import NoteService
from src.services.markdown import MarkdownService
from src.enums.user import UserRole


router = APIRouter(
    prefix="/notes",
    tags=["Notes"],
)


@router.get(
    "/",
    response_model=list[NoteGet],
)
async def get_my_notes(
    offset: int = 0,
    limit: int = 10,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    notes = note_service.get_all(owner_id=current_user.id, limit=limit, offset=offset)
    return notes


@router.get(
    "/{note_id}",
    responses={
        200: {
            "content": {
                "application/json": {"example": {"message": "Hello JSON"}},
                "text/plain": {"example": "Hello Plain Text"},
            },
            "description": "Return notes as JSON or plain text",
        }
    },
    response_model=NoteRead,
)
async def get_note_by_id(
    request: Request,
    note_id: int,
    note_service: NoteService = Depends(get_note_service),
    markdown_service: MarkdownService = Depends(get_markdown_service),
    current_user=Depends(get_current_user()),
):
    note = note_service.get_note_by_id(owner_id=current_user.id, note_id=note_id)
    accept_header = request.headers.get("accept", "")
    if "text/plain" in accept_header:
        result = markdown_service.format_note_to_plain_text(note)
        return PlainTextResponse(result)
    return note


@router.get("/deleted", response_model=list[NoteGet])
async def get_my_deleted_notes(
    offset: int = 0,
    limit: int = 10,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    return note_service.get_deleted_notes(
        owner_id=current_user.id, offset=offset, limit=limit
    )


@router.get("/all", response_model=list[NoteGet])
def get_all_notes(
    offset: int = 0,
    limit: int = 10,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user(required_role=UserRole.ADMIN.value)),
):
    return note_service.get_all_notes(limit=limit, offset=offset)


@router.get("/{note_id}/history", response_model=list[HistoryGet])
def get_note_history(
    note_id: int,
    offset: int = 0,
    limit: int = 10,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    return note_service.get_note_versions(
        note_id, current_user.id, limit=limit, offset=offset
    )


@router.post("/", response_model=NoteGet)
def create_note(
    note: NoteCreate,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    return note_service.create_note(note.model_dump(), owner_id=current_user.id)


@router.delete("/{note_id}")
def delete_note(
    note_id: int,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    success = note_service.delete_note(note_id, owner_id=current_user.id)
    return {"deleted": success}


@router.delete("/{note_id}/{folder_id}")
def remove_note_from_folder(
    note_id: int,
    folder_id: int,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    return note_service.remove_note_from_folder(note_id, folder_id, current_user.id)


@router.patch("/{note_id}")
def restore_note(
    note_id: int,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    restored = note_service.restore_note(note_id, current_user.id)
    return {"restored": restored}


@router.patch("/")
def update_note(
    note_data: NoteUpdate,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    updated = note_service.update_note(note_data.model_dump(), current_user.id)
    return {"updated": updated}


@router.patch("/{note_id}/{version_id}")
def restore_version(
    note_id: int,
    version_id: int,
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    restored = note_service.restore_version(note_id, version_id, current_user.id)
    return {"version restore": restored}
