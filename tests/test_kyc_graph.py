
import pytest
from pydantic import ValidationError

from src.graph import WorkflowState, kyc_graph
from src.schemas import ApplicantCase


@pytest.mark.parametrize(
    (
        "scenario, document_number, pep_declared, expected_score, expected_level, "
        "expected_review, expected_sanctions_status"
    ),
    [
        ("clean", "IND12345", False, 20, "low", False, "no_match"),

        ("pep", "IND12345", True, 70, "high", True, "no_match"),

        ("sanctions", "IND12399", False, 100, "high", True, "match"),

        ("both", "IND12399", True, 100, "high", True, "match"),

        ("missing_document", None, False, 45, "medium", True, "not_screened"),

        ("blank_document", "   ", False, 45, "medium", True, "not_screened"),
    ]
)
def test_kyc_workflow(
    scenario,
    document_number,
    pep_declared,
    expected_score,
    expected_level,
    expected_review,
    expected_sanctions_status,
):

    applicant = ApplicantCase(
        case_id=f"KYC-{scenario}",
        full_name="Alex Morgan",
        date_of_birth="1990-05-15",
        nationality="Indian",
        document_number=document_number,
        pep_declared=pep_declared
    )

    initial_state: WorkflowState = {
        "applicant": applicant,
        "path": []
    }

    result = kyc_graph.invoke(initial_state)

    assert result["screening"].sanctions_status == expected_sanctions_status

    # Check risk score
    assert result["risk"].score == expected_score

    # Check risk category
    assert result["risk"].level == expected_level

    # Check workflow path
    assert result["path"] == (
        ["extract", "screen", "risk", "human_review"]
        if expected_review
        else ["extract", "screen", "risk"]
    )

    # Check human review routing
    assert ("human_decision" in result) == expected_review


@pytest.mark.parametrize("document_number", ["", "   ", None])
def test_missing_document_number_routes_to_human_review(document_number):
    applicant = ApplicantCase(
        case_id="KYC-missing-document",
        full_name="Alex Morgan",
        date_of_birth="1990-05-15",
        nationality="Indian",
        document_number=document_number,
    )
    initial_state: WorkflowState = {
        "applicant": applicant,
        "path": [],
    }

    result = kyc_graph.invoke(initial_state)

    assert result["screening"].sanctions_status == "not_screened"
    assert "human_review" in result["path"]


def test_blank_full_name_is_rejected():
    with pytest.raises(ValidationError):
        ApplicantCase(
            case_id="KYC-blank-name",
            full_name="   ",
            date_of_birth="1990-05-15",
            nationality="Indian",
        )
