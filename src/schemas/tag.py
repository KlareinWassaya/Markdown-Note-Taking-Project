from datetime import datetime

from pydantic import BaseModel


class TagCreate(BaseModel):
    name: str


class TagGet(TagCreate):
    id: int
    created_at: datetime
    is_deleted: bool

    class Config:
        from_attributes = True


class NoteTagCreate(BaseModel):
    tag_id: int
    note_id: int


class TagOut(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True
