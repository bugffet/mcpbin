"""Prompt templates for MCP testing."""

from mcpbin.core import mcp


@mcp.prompt
def echo_prompt(message: str) -> str:
    """Echo user input as a prompt message.

    Args:
        message: The message to echo
    """
    return message


@mcp.prompt
def system_prompt(content: str = "You are a helpful assistant.") -> list[dict[str, str]]:
    """Return a configurable system prompt.

    Args:
        content: The system prompt content (default: "You are a helpful assistant.")
    """
    return [{"role": "system", "content": content}]
