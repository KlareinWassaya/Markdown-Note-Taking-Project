from fastapi import Depends
from sqlalchemy.orm import Session

from src.common.db.connection import get_db
from src.dependencies.external_api import LanguageToolClient
from src.repositories.grammar_issue import GrammarIssueRepository
from src.services.grammar_check import GrammarCheckService


def get_grammar_service(db: Session = Depends(get_db)):
    language_tool = LanguageToolClient()
    repo = GrammarIssueRepository(db)
    grammar_service = GrammarCheckService(repo, language_tool)

    return grammar_service
