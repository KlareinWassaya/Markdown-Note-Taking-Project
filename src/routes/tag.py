from fastapi import APIRouter, Depends

from src.dependencies.auth import get_current_user
from src.dependencies.tag import get_tag_service
from src.schemas.note import NoteOut
from src.schemas.tag import TagCreate, TagGet, TagOut
from src.services.tag import TagService

router = APIRouter(
    prefix="/tags",
    tags=["Tags"],
)


@router.post("/", response_model=TagGet)
def create_tag(
    tag: TagCreate,
    tag_service: TagService = Depends(get_tag_service),
    current_user=Depends(get_current_user()),
):
    return tag_service.create_tag(tag.model_dump(), current_user.id)


@router.get("/", response_model=list[TagGet])
def view_tags(
    offset: int = 0,
    limit: int = 10,
    tag_service: TagService = Depends(get_tag_service),
    current_user=Depends(get_current_user()),
):
    return tag_service.get_tags(limit=limit, offset=offset, owner_id=current_user.id)


@router.post("/{note_id}/{tag_id}")
def add_tag_to_note(
    note_id: int,
    tag_id: int,
    tag_service: TagService = Depends(get_tag_service),
    current_user=Depends(get_current_user()),
):
    note_tag = {"note_id": note_id, "tag_id": tag_id}
    return tag_service.add_tag_to_note(note_tag, current_user.id)


@router.delete("/{note_id}/{tag_id}")
def delete_tag_from_note(
    note_id: int,
    tag_id: int,
    tag_service: TagService = Depends(get_tag_service),
    current_user=Depends(get_current_user()),
):
    removed = tag_service.delete_tag_from_note(note_id, tag_id, current_user.id)
    return {"success": removed}


@router.get("/{tag_id}/notes", response_model=list[NoteOut])
def view_tag_notes(
    tag_id: int,
    offset: int = 0,
    limit: int = 10,
    tag_service: TagService = Depends(get_tag_service),
    current_user=Depends(get_current_user()),
):
    return tag_service.get_tag_notes(
        tag_id, current_user.id, offset=offset, limit=limit
    )


@router.get("/{note_id}/tags", response_model=list[TagOut])
def view_note_tags(
    note_id: int,
    offset: int = 0,
    limit: int = 10,
    tag_service: TagService = Depends(get_tag_service),
    current_user=Depends(get_current_user()),
):
    return tag_service.get_note_tags(
        note_id, current_user.id, offset=offset, limit=limit
    )
