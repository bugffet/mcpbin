"""Tests for mcpbin server."""

import sys

import pytest
from fastmcp.client import Client

sys.path.insert(0, "src")
from mcpbin.server import mcp


@pytest.fixture
async def client():
    async with Client(transport=mcp) as c:
        yield c


async def test_hello_tool(client: Client):
    """Test the hello tool."""
    tools = await client.list_tools()
    assert any(t.name == "hello" for t in tools)

    result = await client.call_tool("hello", {"name": "FastMCP"})
    assert result.data == "Hello, FastMCP!"


async def test_hello_tool_default(client: Client):
    """Test the hello tool with default name."""
    result = await client.call_tool("hello", {})
    assert result.data == "Hello, World!"


async def test_info_resource(client: Client):
    """Test the info resource."""
    resources = await client.list_resources()
    assert any(str(r.uri) == "resource://info" for r in resources)
