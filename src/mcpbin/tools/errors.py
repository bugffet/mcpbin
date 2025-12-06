"""Error simulation tools for MCP testing."""

import random
from typing import Any

from fastmcp.exceptions import ToolError

from mcpbin.core import mcp


@mcp.tool
def status_error(message: str, code: str = "ERROR") -> None:
    """Raise an error with the specified message and optional error code.

    Args:
        message: The error message to return
        code: Optional error code (default: "ERROR")
    """
    raise ToolError(f"[{code}] {message}")


@mcp.tool
def random_error(failure_rate: float = 0.5, seed: int | None = None) -> dict[str, Any]:
    """Randomly succeed or fail based on the failure rate.

    Args:
        failure_rate: Probability of failure between 0.0 and 1.0 (default: 0.5)
        seed: Optional seed for deterministic behavior
    """
    if seed is not None:
        random.seed(seed)

    if random.random() < failure_rate:
        raise ToolError("Random failure occurred")

    return {"success": True, "failure_rate": failure_rate}
