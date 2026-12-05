
from typing import TypedDict

from langgraph.graph import StateGraph, END

from src.schemas import (
    ApplicantCase,
    ExtractedFields,
    ScreeningResult,
    RiskScore,
    HumanDecision
)
from src.nodes import (
    extract_node,
    screen_node,
    risk_node,
    human_review_node
)


# Shared state travelling through the graph
class WorkflowState(TypedDict, total=False):

    applicant: ApplicantCase
    extracted: ExtractedFields
    screening: ScreeningResult
    risk: RiskScore
    human_decision: HumanDecision
    path: list[str]


# Conditional routing after risk assessment
def route_after_risk(state):

    if state["screening"].sanctions_status == "not_screened":
        return "human_review"

    risk = state["risk"]

    if risk.level == "low":
        return "end"

    return "human_review"


# Create graph
builder = StateGraph(WorkflowState)


# Register four nodes
builder.add_node("extract", extract_node)
builder.add_node("screen", screen_node)
builder.add_node("risk", risk_node)
builder.add_node("human_review", human_review_node)


# Define starting point
builder.set_entry_point("extract")


# Connect sequential nodes
builder.add_edge("extract", "screen")
builder.add_edge("screen", "risk")


# Conditional routing
builder.add_conditional_edges(
    "risk",
    route_after_risk,
    {
        "human_review": "human_review",
        "end": END
    }
)


# Human review finishes the workflow
builder.add_edge("human_review", END)


# Compile graph
kyc_graph = builder.compile()

# Run sample workflow only when this file is executed directly
if __name__ == "__main__":
    # Sample applicant
    sample_applicant = ApplicantCase(
        case_id="KYC-001",
        full_name="Alex Morgan",
        date_of_birth="1990-05-15",
        nationality="Indian",
        document_number="IND12345",
        pep_declared=True
    )

    # Initial state
    initial_state = {
        "applicant": sample_applicant,
        "path": []
    }

    # Execute graph
    final_state = kyc_graph.invoke(initial_state)

    # Print execution path
    print("\nWORKFLOW PATH:")
    print(" -> ".join(final_state["path"]))

    # Print final state
    print("\nFINAL STATE:")

    for key, value in final_state.items():

        if hasattr(value, "model_dump"):
            print(key, ":", value.model_dump())

        else:
            print(key, ":", value)