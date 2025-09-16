from fastapi import APIRouter, Depends

from src.dependencies.auth import get_current_user
from src.dependencies.backup import get_backup_service
from src.services.backup import DropboxService

router = APIRouter(
    prefix="/backup",
    tags=["Backup"],
)


@router.post("/dropbox")
def backup_notes(
    note_id: int,
    backup_service: DropboxService = Depends(get_backup_service),
    current_user=Depends(get_current_user()),
):
    return backup_service.upload_note(note_id, current_user.id)
