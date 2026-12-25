
from src.schemas import (
    ApplicantCase,
    ExtractedFields,
    ScreeningResult,
    RiskScore,
    HumanDecision
)


# NODE 1: Extract
def extract_node(state):

    applicant = state["applicant"]

    # Stubbed extraction: copying existing fields.
    # Later, this can be replaced with an LLM or OCR extraction.

    extracted = ExtractedFields(
        full_name=applicant.full_name,
        date_of_birth=applicant.date_of_birth,
        nationality=applicant.nationality,
        document_number=applicant.document_number,
        pep_declared=applicant.pep_declared
    )

    return {
        "extracted": extracted,
        "path": state["path"] + ["extract"]
    }


# NODE 2: Screening
def screen_node(state):

    extracted = state["extracted"]

    # Simulated screening results. Missing identifiers are not a clean result.
    if not extracted.document_number or not extracted.document_number.strip():
        sanctions_status = "not_screened"
    elif extracted.document_number.endswith("99"):
        sanctions_status = "match"
    else:
        sanctions_status = "no_match"

    pep_match = extracted.pep_declared

    notes = []

    if sanctions_status == "match":
        notes.append("Possible sanctions match")
    elif sanctions_status == "not_screened":
        notes.append("Sanctions screening not performed: document number missing")

    if pep_match:
        notes.append("PEP match detected")

    screening = ScreeningResult(
        sanctions_status=sanctions_status,
        pep_match=pep_match,
        screening_notes=notes
    )

    return {
        "screening": screening,
        "path": state["path"] + ["screen"]
    }


# NODE 3: Risk assessment

def risk_node(state):

    screening = state["screening"]
    extracted = state["extracted"]

    score = 20
    reasons = []

    if screening.sanctions_status == "match":
        score += 80
        reasons.append("Possible sanctions match")

    if screening.pep_match:
        score += 50
        reasons.append("PEP match detected")

    # New rule: missing document number
    doc = extracted.document_number
    if not doc or not doc.strip():
        score += 25
        reasons.append("Document number missing")

    score = min(score, 100)

    if score >= 70:
        level = "high"
    elif score >= 40:
        level = "medium"
    else:
        level = "low"

    risk = RiskScore(
        score=score,
        level=level,
        reasons=reasons
    )

    return {
        "risk": risk,
        "path": state["path"] + ["risk"]
    }



# NODE 4: Human review
def human_review_node(state):

    risk = state["risk"]

    # Stubbed human decision.
    # This is NOT a real human approval.

    decision = HumanDecision(
        decision="request_more_information",
        reviewer="Demo Reviewer",
        comments=(
            f"Manual review required for "
            f"{risk.level} risk case."
        )
    )

    return {
        "human_decision": decision,
        "path": state["path"] + ["human_review"]
    }
