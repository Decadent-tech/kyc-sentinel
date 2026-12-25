# ADR 001: Workflow, Not a Free Agent

## Status

Accepted

## Context

KYC workflows involve regulated decisions, sensitive customer information, and mandatory verification steps. These steps should not be left entirely to autonomous agent decisions.

Unrestricted autonomous agent behaviour could introduce unpredictable execution paths and inconsistent decisions.

## Decision

Use a fixed LangGraph workflow with predefined nodes and conditional routing.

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

## Alternatives Considered

### 1. Free-form ReAct Agent

A ReAct agent independently reasons about which tools to call and what actions to take.

This offers flexibility but introduces less predictable execution paths. For a regulated KYC workflow, mandatory verification steps should not be left entirely to autonomous agent decisions.

### 2. Single Large LLM Prompt

A single prompt could handle extraction, screening, risk assessment, and recommendations.

However, combining all responsibilities makes individual stages harder to test, validate, monitor, and audit independently.

### Selected Approach

A deterministic LangGraph workflow provides explicit stage boundaries, conditional routing, and controlled human-review checkpoints.

## Consequences

The system sacrifices some agent autonomy in exchange for greater control, explainability, and governance.

Future LLM calls will operate within predefined nodes rather than independently controlling the entire workflow.

## Revisit When

Reconsider this architecture when:

- Document extraction requires advanced LLM-based understanding.
- Screening needs external tools or multiple data sources.
- Workflow complexity requires dynamic task planning.
- New use cases justify limited agent autonomy within controlled boundaries.

Any increase in autonomy must preserve mandatory verification steps, auditability, and human oversight for consequential decisions.