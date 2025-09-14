from datetime import datetime

from pydantic import BaseModel


class FolderCreate(BaseModel):
    title: str


class FolderGet(FolderCreate):
    id: int
    created_at: datetime
    is_deleted: bool
    user_id: int

    class Config:
        from_attribute = True
