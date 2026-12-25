import pytest

from src.mcp_server import screen_applicant
from mcp.server.mcpserver.exceptions import ToolError   

def test_valid_document_without_simulated_sanctions_suffix():
    result = screen_applicant("IND12345")

    assert result == {
        "sanctions_status": "no_match",
        "pep_match": False,
        "screening_notes": [],
    }


def test_valid_document_with_simulated_sanctions_suffix():
    result = screen_applicant("IND12399")

    assert result == {
        "sanctions_status": "match",
        "pep_match": False,
        "screening_notes": ["Possible sanctions match"],
    }


def test_malformed_document_number_returns_validation_error():
    with pytest.raises(ToolError, match="IND followed by 5 digits"):
        screen_applicant("not-a-document")


def test_missing_document_number_returns_not_screened():
    result = screen_applicant()

    assert result == {
        "sanctions_status": "not_screened",
        "pep_match": False,
        "screening_notes": [
            "Sanctions screening not performed: document number missing"
        ],
    }