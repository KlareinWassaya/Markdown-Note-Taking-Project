from sqlalchemy.orm import Session

from src.models.grammar_issue import GrammarIssue


class GrammarIssueRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_all(self, issues: list[GrammarIssue]):
        self.db.add_all(issues)
        self.db.commit()
        for issue in issues:
            self.db.refresh(issue)
        return issues

    def get_by_version(self, version_id: int):
        return (
            self.db.query(GrammarIssue)
            .filter(GrammarIssue.version_id == version_id)
            .all()
        )

    def get_by_hashed_content(self, hashed_content: str):
        return (
            self.db.query(GrammarIssue)
            .filter(GrammarIssue.hashed_content == hashed_content)
            .all()
        )
