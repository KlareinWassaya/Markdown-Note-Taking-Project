from fastapi import APIRouter, Depends

from src.dependencies.auth import get_current_user
from src.dependencies.grammar_check import get_grammar_service
from src.dependencies.note import get_note_service
from src.schemas.grammar_issue import GrammarCheckResponse, GrammarIssueRead
from src.services.grammar_check import GrammarCheckService
from src.services.note import NoteService

router = APIRouter(
    prefix="/grammar_check",
    tags=["Grammar Check"],
)


@router.post("/", response_model=GrammarCheckResponse)
def check_grammar(
    note_id: int,
    grammar_service: GrammarCheckService = Depends(get_grammar_service),
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    note = note_service.get_note_by_id(note_id, current_user.id)
    issues = grammar_service.check_note_grammar(note)
    return issues


@router.get("/{note_id}/{version_id}", response_model=list[GrammarIssueRead])
def get_note_issues(
    note_id: int,
    version_id: int,
    grammar_service: GrammarCheckService = Depends(get_grammar_service),
    note_service: NoteService = Depends(get_note_service),
    current_user=Depends(get_current_user()),
):
    note = note_service.get_note_by_id(note_id=note_id, owner_id=current_user.id)
    return grammar_service.get_note_issues(version_id=version_id, note_id=note_id)
