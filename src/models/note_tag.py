from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, ForeignKey, Integer
from sqlalchemy.orm import relationship

from src.models.base import SCHEMA_NAME, Base
from src.models.tag import Tag


class NoteTag(Base):
    __tablename__ = "note_tags"

    note_id = Column(
        Integer,
        ForeignKey(f"{SCHEMA_NAME}.notes.id"),
        primary_key=True,
        nullable=False,
        index=True,
    )
    tag_id = Column(
        Integer,
        ForeignKey(f"{SCHEMA_NAME}.tags.id"),
        primary_key=True,
        nullable=False,
        index=True,
    )
    assigned_at = Column(
        DateTime, nullable=False, index=True, default=datetime.now(timezone.utc)
    )

    note = relationship("Note", back_populates="tag_links")
    tag = relationship("Tag", back_populates="note_links")
