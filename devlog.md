
# Development Log

## Milestone 001 - Initial KYC Workflow

Date: 04 December 2026

### Objective

Build an end-to-end KYC workflow using LangGraph
without requiring external LLM API calls.

### Completed

- Created project structure.
- Defined five Pydantic schemas.
- Implemented four workflow nodes.
- Implemented conditional risk-based routing.
- Added simulated human review.
- Created a sample applicant case.

### Current Design

Extraction -> Screening -> Risk Assessment

Low risk -> End

Medium/High risk -> Human Review -> End

### Known Limitations

- Extraction is stubbed.
- Screening uses simulated rules.
- Risk scoring is illustrative.
- Human review is simulated.
- No external LLM or banking API integration.

## Milestone 002 - Schema Validation and Development Dependencies

Date: 08 December 2026

### Objective

Improve input validation in the KYC workflow and separate development dependencies from application dependencies.

### Completed

- Added a reusable `validate_non_empty_string()` helper.
- Added Pydantic field validation to `ApplicantCase` for case ID, full name, date of birth, and nationality.
- Added Pydantic field validation to `ExtractedFields` for full name, date of birth, and nationality.
- Verified that whitespace-only values raise a Pydantic `ValidationError`.
- Verified that valid applicant data is accepted.
- Preserved `document_number` as an optional field.
- Created `requirements-dev.txt`.
- Added `pytest` and pinned `mcp==2.3.0` as development dependencies.
- Installed and verified both development dependencies in the project virtual environment.

### Current Design

Application dependencies -> `requirements.txt`

Development dependencies -> `requirements-dev.txt`

Input validation -> Pydantic field validators

### Known Limitations

- Document extraction remains stubbed.
- Screening continues to use simulated rules.
- Risk scoring remains illustrative.
- Human review is simulated.
- No external LLM or banking API integration.

### Next Milestone

- Introduce actual document extraction.
- Add confidence-based validation.
- Implement LangGraph human-in-the-loop interrupts.
- Add audit logging.
- Continue expanding automated test coverage.