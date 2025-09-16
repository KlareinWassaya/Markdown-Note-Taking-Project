from datetime import datetime, timezone

from sqlalchemy import (
    JSON,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import relationship

from src.models.base import SCHEMA_NAME, Base


class GrammarIssue(Base):
    __tablename__ = "grammar_issues"

    id = Column(Integer, primary_key=True, autoincrement=True)
    hashed_content = Column(String, index=True)

    message = Column(String, nullable=False)
    short_message = Column(String, nullable=True)
    sentence = Column(String, nullable=True)
    offset = Column(Integer, nullable=True)
    length = Column(Integer, nullable=True)
    suggestions = Column(JSON, nullable=True)
    issue_type = Column(String, nullable=True)
    category = Column(String, nullable=True)
    confidence = Column(Float, nullable=True)
    created_at = Column(
        DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    version_id = Column(
        Integer, ForeignKey(f"{SCHEMA_NAME}.history.id"), nullable=False
    )
    version = relationship("History", back_populates="grammar_issues")
