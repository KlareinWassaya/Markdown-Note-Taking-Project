from datetime import datetime
from typing import Optional

from pydantic import BaseModel, constr

MarkdownStr = constr(min_length=1)


class NoteCreate(BaseModel):
    title: str
    content: str


class NoteGet(BaseModel):
    id: int
    title: str
    is_deleted: bool
    owner_id: int
    folder_id: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True


class NoteRead(NoteGet):
    content: str


class NoteUpdate(BaseModel):
    id: int
    content: str


class HistoryGet(BaseModel):
    note_id: int
    id: int
    content: str

    class Config:
        from_attributes = True


class NoteOut(BaseModel):
    id: int
    title: str
    content: str

    class Config:
        from_attributes = True


class TagNotes(BaseModel):
    title: str
    notes: list[NoteOut]

    class Config:
        from_attributes = True
