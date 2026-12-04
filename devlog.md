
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

### Next Milestone

- Introduce actual document extraction.
- Add confidence-based validation.
- Implement LangGraph human-in-the-loop interrupts.
- Add audit logging.
- Introduce test cases.
