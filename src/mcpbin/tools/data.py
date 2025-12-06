"""Data utility tools for MCP testing."""

import base64
import uuid as uuid_module
from datetime import UTC, datetime

from fastmcp.exceptions import ToolError

from mcpbin.core import mcp


@mcp.tool
def generate_uuid() -> str:
    """Generate and return a new UUID v4."""
    return str(uuid_module.uuid4())


@mcp.tool
def timestamp(format: str = "iso") -> str:
    """Return the current timestamp in various formats.

    Args:
        format: Output format - "iso" for ISO 8601, "unix" for Unix timestamp (default: "iso")
    """
    now = datetime.now(UTC)
    if format == "unix":
        return str(int(now.timestamp()))
    return now.isoformat()


@mcp.tool
def base64_encode(data: str) -> str:
    """Encode a string to base64.

    Args:
        data: The string to encode
    """
    return base64.b64encode(data.encode("utf-8")).decode("ascii")


@mcp.tool
def base64_decode(data: str) -> str:
    """Decode a base64 string.

    Args:
        data: The base64 string to decode
    """
    try:
        return base64.b64decode(data).decode("utf-8")
    except Exception as e:
        raise ToolError(f"Invalid base64 input: {e}")
