"""Grammar check service to check for grammar and spelling issues in notes"""

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.dependencies.external_api import LanguageToolClient
from src.models.grammar_issue import GrammarIssue
from src.repositories.grammar_issue import GrammarIssueRepository


class GrammarCheckService:
    def __init__(
        self, repo: GrammarIssueRepository, language_tool_client: LanguageToolClient
    ):
        self.grammar_issue_repo = repo
        self.language_tool_client = language_tool_client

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

        issues = []
        for match in grammar_check_result.get("matches", []):
            issue = GrammarIssue(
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

    def get_note_issues(self, version_id):
        """Return grammar issues of a specifc version of a note from the database"""
        return self.grammar_issue_repo.get_by_version(version_id=version_id)
