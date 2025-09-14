from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import relationship

from src.models.base import SCHEMA_NAME, Base


class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String, nullable=False)
    created_at = Column(
        DateTime, nullable=False, index=True, default=datetime.now(timezone.utc)
    )
    note_id = Column(Integer, ForeignKey(f"{SCHEMA_NAME}.notes.id"), nullable=False)

    # relationship to Note
    note = relationship("Note", back_populates="versions", foreign_keys=[note_id])
    grammar_issues = relationship("GrammarIssue", back_populates="version")
