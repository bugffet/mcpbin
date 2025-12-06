"""mcpbin - FastMCP server."""

from fastmcp import FastMCP

mcp = FastMCP(name="mcpbin")


@mcp.tool
def hello(name: str = "World") -> str:
    """Say hello to someone."""
    return f"Hello, {name}!"


@mcp.resource("resource://info")
def get_info() -> str:
    """Get server information."""
    return "mcpbin v0.1.0 - A FastMCP server"
