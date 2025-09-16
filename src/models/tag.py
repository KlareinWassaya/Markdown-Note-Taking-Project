from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from src.models.base import Base, SCHEMA_NAME


class Tag(Base):
    __tablename__ = "tags"

    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey(f"{SCHEMA_NAME}.users.id"))
    name = Column(String(50), nullable=False, unique=True)
    created_at = Column(
        DateTime, nullable=False, index=True, default=datetime.now(timezone.utc)
    )
    is_deleted = Column(Boolean, default=False)

    note_links = relationship("NoteTag", back_populates="tag")
    user = relationship("User", back_populates="tags")
