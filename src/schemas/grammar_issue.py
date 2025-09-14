from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class GrammarIssueRead(BaseModel):
    id: int
    message: str
    short_message: Optional[str] = None
    sentence: Optional[str] = None
    offset: Optional[int] = None
    length: Optional[int] = None
    suggestions: List[str] = []
    issue_type: Optional[str] = None
    category: Optional[str] = None
    confidence: Optional[float] = None
    created_at: datetime
    version_id: int

    class Config:
        from_attributes = True


class GrammarCheckResponse(BaseModel):
    status: str
    message: str
    issues: List[GrammarIssueRead]
