
from typing import Literal

from pydantic import BaseModel, Field, field_validator


def validate_non_empty_string(value: str) -> str:
    if not value.strip():
        raise ValueError("Field cannot be empty or whitespace only")
    return value


# 1. Original customer application
class ApplicantCase(BaseModel):

    case_id: str
    full_name: str
    date_of_birth: str
    nationality: str
    document_number: str | None = None
    pep_declared: bool = False
    
    @field_validator(
    "case_id",
    "full_name",
    "date_of_birth",
    "nationality"
)
    @classmethod
    def check_required_strings(cls, value: str) -> str:
        return validate_non_empty_string(value)
    
    


# 2. Information extracted from documents
class ExtractedFields(BaseModel):
    full_name: str
    date_of_birth: str
    nationality: str
    document_number: str | None = None
    pep_declared: bool

    @field_validator(
        "full_name",
        "date_of_birth",
        "nationality"
    )
    @classmethod
    def check_required_strings(cls, value: str) -> str:
        return validate_non_empty_string(value)


# 3. Screening results
class ScreeningResult(BaseModel):
    sanctions_status: Literal["match", "no_match", "not_screened"]
    pep_match: bool
    screening_notes: list[str] = Field(default_factory=list)


# 4. Risk assessment
class RiskScore(BaseModel):
    score: int = Field(ge=0, le=100)
    level: Literal["low", "medium", "high"]
    reasons: list[str] = Field(default_factory=list)


# 5. Human review decision
class HumanDecision(BaseModel):
    decision: Literal[
        "approved",
        "rejected",
        "request_more_information"
    ]
    reviewer: str
    comments: str
