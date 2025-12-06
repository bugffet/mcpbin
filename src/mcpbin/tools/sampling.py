"""Sampling tools for MCP testing."""

from typing import Any

from fastmcp import Context
from fastmcp.client.sampling import SamplingMessage
from mcp.types import TextContent

from mcpbin.core import mcp


@mcp.tool
async def sample_echo(message: str, ctx: Context) -> dict[str, Any]:
    """Send a message to the client's LLM and return the response.

    Args:
        message: The message to send to the LLM
    """
    response = await ctx.sample(message)
    return {"response": response.text}


@mcp.tool
async def sample_with_system(
    message: str,
    system_prompt: str | None = None,
    ctx: Context = None,
) -> dict[str, Any]:
    """Send a message with an optional system prompt to the client's LLM.

    Args:
        message: The message to send to the LLM
        system_prompt: Optional system prompt to guide the LLM
    """
    response = await ctx.sample(message, system_prompt=system_prompt)
    return {"response": response.text, "system_prompt": system_prompt}


@mcp.tool
async def sample_with_params(
    message: str,
    temperature: float | None = None,
    max_tokens: int | None = None,
    ctx: Context = None,
) -> dict[str, Any]:
    """Send a message with configurable sampling parameters.

    Args:
        message: The message to send to the LLM
        temperature: Sampling temperature (0.0 to 1.0)
        max_tokens: Maximum tokens to generate
    """
    kwargs: dict[str, Any] = {}
    if temperature is not None:
        kwargs["temperature"] = temperature
    if max_tokens is not None:
        kwargs["max_tokens"] = max_tokens

    response = await ctx.sample(message, **kwargs)
    return {
        "response": response.text,
        "params": {
            "temperature": temperature,
            "max_tokens": max_tokens,
        },
    }


@mcp.tool
async def sample_multi_turn(
    messages: list[dict[str, str]],
    system_prompt: str | None = None,
    ctx: Context = None,
) -> dict[str, Any]:
    """Send a multi-turn conversation to the client's LLM.

    Args:
        messages: List of messages with 'role' (user/assistant) and 'content'
        system_prompt: Optional system prompt
    """
    sampling_messages = [
        SamplingMessage(
            role=msg["role"], content=TextContent(type="text", text=msg["content"])
        )
        for msg in messages
    ]
    response = await ctx.sample(sampling_messages, system_prompt=system_prompt)
    return {
        "response": response.text,
        "turn_count": len(messages),
    }
