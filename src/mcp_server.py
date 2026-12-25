
import re
import sys
from pathlib import Path
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from mcp.server import MCPServer

from src.nodes import screen_node
from src.schemas import ExtractedFields


mcp = MCPServer("KYC Sentinel")


@mcp.tool()
def screen_applicant(
    document_number: str | None = None,
    pep_declared: bool = False,
) -> dict:
    """Screen an applicant using the existing KYC sanctions-screening stub."""

    if (
        document_number is not None
        and re.fullmatch(r"IND\d{5}", document_number) is None
    ):
        raise ToolError(
            "document_number must use the format IND followed by 5 digits"
        )

    extracted = ExtractedFields(
        full_name="Unknown",
        date_of_birth="Unknown",
        nationality="Unknown",
        document_number=document_number,
        pep_declared=pep_declared,
    )

    result = screen_node({
        "extracted": extracted,
        "path": [],
    })

    screening = result["screening"]

    return {
        "sanctions_status": screening.sanctions_status,
        "pep_match": screening.pep_match,
        "screening_notes": screening.screening_notes,
    }


if __name__ == "__main__":
    mcp.run()