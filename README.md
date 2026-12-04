
# KYC Sentinel

**Status: Prototype**

KYC Sentinel is a rule-driven, LangGraph-based workflow
prototype for customer onboarding and KYC risk assessment.

## Objective

Demonstrate a controlled KYC workflow consisting of:

1. Applicant information extraction
2. PEP and sanctions screening
3. Risk scoring
4. Human review for non-low-risk cases

## Architecture

The workflow uses a fixed LangGraph with conditional routing.

- Low-risk cases proceed directly to completion.
- Medium- and high-risk cases are routed for human review.

## Technology Stack

- Python
- Pydantic
- LangGraph

## Current Scope

- Typed applicant and screening schemas
- Stubbed extraction and screening logic
- Rule-based risk scoring
- Conditional graph execution
- Simulated human review

## Limitations

This is an educational prototype.

It does not connect to actual sanctions databases,
production OCR systems, or banking infrastructure.

Human review is simulated rather than interactive.

## Run Locally

```bash
pip install -r requirements.txt
python -m src.graph
```
