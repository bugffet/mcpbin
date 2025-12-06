"""Elicitation tools for MCP testing."""

from typing import Any, Literal

from fastmcp import Context
from pydantic import BaseModel

from mcpbin.core import mcp


class PersonInfo(BaseModel):
    """Schema for structured elicitation testing."""

    name: str
    age: int


@mcp.tool
async def elicit_string(prompt: str, ctx: Context) -> dict[str, Any]:
    """Request a string input from the user.

    Args:
        prompt: The prompt to display to the user
    """
    result = await ctx.elicit(prompt, response_type=str)
    return {"action": result.action, "data": result.data if result.action == "accept" else None}


@mcp.tool
async def elicit_number(prompt: str, ctx: Context) -> dict[str, Any]:
    """Request an integer input from the user.

    Args:
        prompt: The prompt to display to the user
    """
    result = await ctx.elicit(prompt, response_type=int)
    return {"action": result.action, "data": result.data if result.action == "accept" else None}


@mcp.tool
async def elicit_boolean(prompt: str, ctx: Context) -> dict[str, Any]:
    """Request a boolean input from the user.

    Args:
        prompt: The prompt to display to the user
    """
    result = await ctx.elicit(prompt, response_type=bool)
    return {"action": result.action, "data": result.data if result.action == "accept" else None}


@mcp.tool
async def elicit_choice(
    prompt: str,
    choices: list[str],
    ctx: Context,
) -> dict[str, Any]:
    """Request the user to select from predefined choices.

    Args:
        prompt: The prompt to display to the user
        choices: List of choices (must be 2-4 items for Literal type)
    """
    # Create dynamic Literal type based on choices
    # Note: FastMCP handles this by accepting the choices and validating
    if len(choices) == 2:
        response_type = Literal[choices[0], choices[1]]  # type: ignore[valid-type]
    elif len(choices) == 3:
        response_type = Literal[choices[0], choices[1], choices[2]]  # type: ignore[valid-type]
    elif len(choices) >= 4:
        response_type = Literal[choices[0], choices[1], choices[2], choices[3]]  # type: ignore[valid-type]
    else:
        return {"action": "error", "data": None, "error": "choices must have 2-4 items"}

    result = await ctx.elicit(prompt, response_type=response_type)
    return {"action": result.action, "data": result.data if result.action == "accept" else None}


@mcp.tool
async def elicit_structured(prompt: str, ctx: Context) -> dict[str, Any]:
    """Request structured data (name and age) from the user.

    Args:
        prompt: The prompt to display to the user
    """
    result = await ctx.elicit(prompt, response_type=PersonInfo)
    if result.action == "accept" and result.data:
        return {
            "action": result.action,
            "data": {"name": result.data.name, "age": result.data.age},
        }
    return {"action": result.action, "data": None}
