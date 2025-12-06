"""Resource templates for MCP testing."""

import os
from typing import Any

from mcpbin.core import mcp

MAX_BYTES_SIZE = 10 * 1024 * 1024  # 10MB


@mcp.resource("resource://echo/{message}")
def echo_resource(message: str) -> str:
    """Echo the message parameter as resource content."""
    return message


@mcp.resource("resource://bytes/{size}")
def bytes_resource(size: int) -> bytes:
    """Return random bytes of the specified size (max 10MB)."""
    actual_size = min(int(size), MAX_BYTES_SIZE)
    return os.urandom(actual_size)


@mcp.resource("resource://json/sample")
def json_sample_resource() -> dict[str, Any]:
    """Return sample JSON data with various types for testing."""
    return {
        "string": "hello world",
        "integer": 42,
        "float": 3.14159,
        "boolean": True,
        "null": None,
        "array": [1, 2, 3, "four", 5.0],
        "nested": {
            "level1": {
                "level2": "deep value",
            },
        },
    }


@mcp.resource("resource://info")
def get_info() -> str:
    """Get server information."""
    return "mcpbin v0.1.0 - MCP testing server"
