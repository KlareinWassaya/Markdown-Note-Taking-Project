from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from src.models.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    birthdate = Column(DateTime, nullable=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(String(20), nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))

    notes = relationship("Note", back_populates="owner")
    folders = relationship("Folder", back_populates="user")
    tags = relationship("Tag", back_populates="user")
