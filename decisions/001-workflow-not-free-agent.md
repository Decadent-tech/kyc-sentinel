
# ADR 001: Workflow, Not a Free Agent

## Status

Accepted

## Context

KYC workflows involve regulated decisions, sensitive
customer information, and mandatory verification steps.

Unrestricted autonomous agent behaviour could introduce
unpredictable execution paths and inconsistent decisions.

## Decision

Use a fixed LangGraph workflow with predefined nodes
and conditional routing.

The workflow consists of:

1. Extract
2. Screen
3. Risk assessment
4. Human review

## Rationale

A fixed workflow provides:

- Predictable execution
- Traceable decision paths
- Controlled routing
- Explicit human oversight
- Easier testing and auditing

## Consequences

The system sacrifices some agent autonomy in exchange
for greater control, explainability, and governance.

Future LLM calls will operate within predefined nodes
rather than independently controlling the entire workflow.
