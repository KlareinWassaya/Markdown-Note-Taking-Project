from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from src.models.base import SCHEMA_NAME, Base
from src.models.folder import Folder


class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(50), nullable=False)
    current_version_id = Column(
        Integer, ForeignKey(f"{SCHEMA_NAME}.history.id"), nullable=True
    )
    created_at = Column(
        DateTime, nullable=False, index=True, default=datetime.now(timezone.utc)
    )
    owner_id = Column(Integer, ForeignKey(f"{SCHEMA_NAME}.users.id"), nullable=False)
    folder_id = Column(
        Integer, ForeignKey(f"{SCHEMA_NAME}.folders.id"), nullable=True, default=None
    )
    is_deleted = Column(Boolean, default=False)

    owner = relationship("User", back_populates="notes")
    folder = relationship("Folder", back_populates="notes")
    tag_links = relationship("NoteTag", back_populates="note")

    # Circular relationships
    versions = relationship(
        "History", back_populates="note", foreign_keys="History.note_id"
    )
    current_version = relationship(
        "History",
        foreign_keys=[current_version_id],
        post_update=True,
        uselist=False,
    )

    @property
    def content(self):
        return self.current_version.content if self.current_version else ""
