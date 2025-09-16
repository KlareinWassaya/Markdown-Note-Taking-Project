from fastapi import APIRouter, Depends

from src.dependencies.auth import get_current_user
from src.dependencies.folder import get_folder_service
from src.schemas.folder import FolderCreate, FolderGet
from src.schemas.note import NoteGet
from src.services.folder import FolderService

router = APIRouter(
    prefix="/folders",
    tags=["Folders"],
)


@router.post("/", response_model=FolderGet)
def create_folder(
    folder: FolderCreate,
    folder_service: FolderService = Depends(get_folder_service),
    current_user=Depends(get_current_user()),
):
    return folder_service.create_folder(folder.model_dump(), current_user.id)


@router.get("/", response_model=list[FolderGet])
def view_folders(
    offset: int = 0,
    limit: int = 10,
    folder_service: FolderService = Depends(get_folder_service),
    current_user=Depends(get_current_user()),
):
    return folder_service.get_folders(current_user.id, limit=limit, offset=offset)


@router.patch("/")
def add_note_to_folder(
    note_id: int,
    folder_id: int,
    folder_service: FolderService = Depends(get_folder_service),
    current_user=Depends(get_current_user()),
):
    return folder_service.put_note_in_folder(note_id, folder_id, current_user.id)


@router.delete("/{folder_id}")
def delete_folder(
    folder_id: int,
    folder_service: FolderService = Depends(get_folder_service),
    current_user=Depends(get_current_user()),
):
    deleted = folder_service.delete_folder(folder_id, current_user.id)
    return {"deleted": deleted}


@router.get("/{folder_id}/notes", response_model=list[NoteGet])
def view_folder_notes(
    folder_id: int,
    offset: int = 0,
    limit: int = 10,
    folder_service: FolderService = Depends(get_folder_service),
    current_user=Depends(get_current_user()),
):
    return folder_service.view_notes_from_folder(
        folder_id, current_user.id, offset=offset, limit=limit
    )
