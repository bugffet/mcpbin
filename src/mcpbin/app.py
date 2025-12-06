"""mcpbin - MCP testing server."""

# Import app first, then register tools/resources/prompts
# Import to register with mcp
import mcpbin.prompts.templates  # noqa: F401
import mcpbin.resources.templates  # noqa: F401
import mcpbin.tools.data  # noqa: F401
import mcpbin.tools.echo  # noqa: F401
import mcpbin.tools.elicitations  # noqa: F401
import mcpbin.tools.errors  # noqa: F401
import mcpbin.tools.sampling  # noqa: F401
import mcpbin.tools.timing  # noqa: F401
from mcpbin.core import mcp  # noqa: F401
