"""Unified registry for AI Tools integrations."""

from enum import Enum
from typing import Optional, Callable, Any
import frappe


class AITool(str, Enum):
    """Available AI tools."""
    MIROFISH = "mirofish"
    OPENVIKING = "openviking"
    PROMPTFOO = "promptfoo"
    IMPERCCABLE = "impeccable"
    AGENCY_AGENTS = "agency_agents"
    HERETIC = "heretic"


class AIToolStatus(str, Enum):
    """Tool availability status."""
    AVAILABLE = "available"
    NOT_CONFIGURED = "not_configured"
    SERVER_DOWN = "server_down"
    MISSING_DEPS = "missing_deps"


# Tool metadata
TOOL_CONFIG = {
    AITool.MIROFISH: {
        "name": "MiroFish",
        "description": "Swarm intelligence predictions",
        "default_url": "http://localhost:5001",
        "server_required": True,
    },
    AITool.OPENVIKING: {
        "name": "OpenViking",
        "description": "Context database with vector search",
        "default_url": "http://localhost:1933",
        "server_required": True,
    },
    AITool.PROMPTFOO: {
        "name": "Promptfoo",
        "description": "LLM evaluation and testing",
        "default_url": None,
        "server_required": False,
    },
    AITool.IMPERCCABLE: {
        "name": "Impeccable",
        "description": "Design language system",
        "default_url": None,
        "server_required": False,
    },
    AITool.AGENCY_AGENTS: {
        "name": "Agency Agents",
        "description": "147 specialized AI agents",
        "default_url": None,
        "server_required": False,
    },
    AITool.HERETIC: {
        "name": "Heretic",
        "description": "Model decensoring",
        "default_url": None,
        "server_required": False,
    },
}


def get_tool(tool: AITool) -> Optional[Any]:
    """Get a tool client instance.
    
    Args:
        tool: The AITool to retrieve
        
    Returns:
        Tool client instance or None if not available
    """
    if tool == AITool.MIROFISH:
        from .mirofish_client import MiroFishClient
        client = MiroFishClient()
        return client if client.is_available() else None
    
    elif tool == AITool.OPENVIKING:
        from .openviking_client import OpenVikingClient
        client = OpenVikingClient()
        return client if client.is_available() else None
    
    # Non-server tools are always "available" conceptually
    elif tool == AITool.PROMPTFOO:
        return {"type": "cli", "command": "promptfoo"}
    
    elif tool == AITool.IMPERCCABLE:
        return {"type": "reference", "path": "~/.gemini/antigravity/skills/impeccable/"}
    
    elif tool == AITool.AGENCY_AGENTS:
        return {"type": "reference", "path": "~/.gemini/antigravity/skills/"}
    
    elif tool == AITool.HERETIC:
        return {"type": "cli", "command": "python ~/.gemini/antigravity/skills/heretic/src/heretic.py"}
    
    return None


def list_tools() -> list[dict]:
    """List all tools and their status.
    
    Returns:
        List of tool status dictionaries
    """
    results = []
    
    for tool in AITool:
        config = TOOL_CONFIG[tool]
        client = get_tool(tool)
        
        if client is None:
            status = AIToolStatus.NOT_CONFIGURED if config["server_required"] else AIToolStatus.AVAILABLE
        else:
            status = AIToolStatus.AVAILABLE
        
        results.append({
            "id": tool.value,
            "name": config["name"],
            "description": config["description"],
            "status": status.value,
        })
    
    return results
