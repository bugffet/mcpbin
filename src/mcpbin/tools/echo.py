"""Echo tools for MCP testing."""

from typing import Any

from fastmcp import Context

from mcpbin.core import mcp


@mcp.tool
def echo(data: dict[str, Any] | None = None) -> dict[str, Any]:
    """Return input data as a JSON object. Useful for testing parameter passing.

    Args:
        data: A JSON object to echo back (default: empty object)
    """
    return data or {}


@mcp.tool
async def echo_context(ctx: Context) -> dict[str, Any]:
    """Return request context information including request ID and metadata."""
    return {
        "request_id": ctx.request_id,
        "client_id": ctx.client_id,
    }
