"""Grammar check service to check for grammar and spelling issues in notes"""

import hashlib

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.dependencies.external_api import LanguageToolClient
from src.models.grammar_issue import GrammarIssue
from src.repositories.grammar_issue import GrammarIssueRepository
from src.repositories.history import HistoryRepository


class GrammarCheckService:
    def __init__(
        self,
        repo: GrammarIssueRepository,
        language_tool_client: LanguageToolClient,
        version_repo: HistoryRepository,
    ):
        self.grammar_issue_repo = repo
        self.language_tool_client = language_tool_client
        self.version_repo = version_repo

    def hash_content_sha256(self, content: str):
        return hashlib.sha256(content.encode("utf-8")).hexdigest()

    def check_note_grammar(self, note):
        """Check for grammar and spelling issues of a note and store it in the database"""
        grammar_check_result = self.language_tool_client.check_grammar(note.content)

        matches = grammar_check_result.get("matches", [])
        if not matches:
            return {
                "status": "no_issues_detected",
                "message": "No grammar or spelling issues were found. Some errors may still go undetected.",
                "issues": [],
            }

        hashed_content = self.hash_content_sha256(note.content)
        existing_issue = self.grammar_issue_repo.get_by_hashed_content(hashed_content)
        if existing_issue:
            return {
                "status": "already_exists",
                "message": "Grammar issues for this content are already stored.",
                "issues": existing_issue,  # optional: return existing issues
            }
        issues = []
        for match in grammar_check_result.get("matches", []):
            issue = GrammarIssue(
                hashed_content=hashed_content,
                message=match.get("message"),
                short_message=match.get("shortMessage"),
                sentence=match.get("sentence"),
                offset=match.get("offset"),
                length=match.get("length"),
                suggestions=[s["value"] for s in match.get("replacements", [])],
                issue_type=match.get("rule", {}).get("issueType"),
                category=match.get("rule", {}).get("category", {}).get("name"),
                confidence=match.get("rule", {}).get("confidence", None),
                version_id=note.current_version_id,
            )
            issues.append(issue)

        saved_issues = self.grammar_issue_repo.create_all(issues)

        return {
            "status": "issues_detected",
            "message": f"We found {len(saved_issues)} potential issue(s).",
            "issues": issues,
        }

    def get_note_issues(self, version_id: int, note_id: int):
        """Return grammar issues of a specifc version of a note from the database"""
        version = self.version_repo.get_version(version_id, note_id)
        hashed_content = self.hash_content_sha256(version.content)
        return self.grammar_issue_repo.get_by_hashed_content(
            hashed_content=hashed_content
        )
