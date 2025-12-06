"""Timing tools for MCP testing."""

import asyncio
from typing import Any

from mcpbin.core import mcp

MAX_DELAY_SECONDS = 3


@mcp.tool
async def delay(seconds: float = 1.0) -> dict[str, Any]:
    """Wait for a specified duration before returning a response.

    Args:
        seconds: Number of seconds to wait (default: 1.0, max: 3)
    """
    actual_delay = min(seconds, MAX_DELAY_SECONDS)
    await asyncio.sleep(actual_delay)
    return {
        "requested_delay": seconds,
        "actual_delay": actual_delay,
        "capped": seconds > MAX_DELAY_SECONDS,
    }
