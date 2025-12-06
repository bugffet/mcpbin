"""Shared test fixtures."""

import sys

import pytest
from fastmcp.client import Client

sys.path.insert(0, "src")
from mcpbin.app import mcp


@pytest.fixture
async def client():
    async with Client(transport=mcp) as c:
        yield c
