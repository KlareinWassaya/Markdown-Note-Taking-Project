from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from src.models.base import SCHEMA_NAME, Base


class Folder(Base):
    __tablename__ = "folders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey(f"{SCHEMA_NAME}.users.id"))
    title = Column(String(50), nullable=False)
    created_at = Column(
        DateTime, nullable=False, index=True, default=datetime.now(timezone.utc)
    )
    is_deleted = Column(Boolean, default=False)

    notes = relationship("Note", back_populates="folder")
    user = relationship("User", back_populates="folders")
