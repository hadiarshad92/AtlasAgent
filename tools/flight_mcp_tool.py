from core.mcp_client import client

_aviation_tools = {}


async def initialize_aviation_tools():
    global _aviation_tools
    if _aviation_tools:
        return

    tools = await client.get_tools(server_name="aviationstack")
    _aviation_tools = {tool.name: tool for tool in tools}

    if not _aviation_tools:
        raise RuntimeError("AviationStack MCP connected but returned no tools.")


async def aviation_mcp_call(tool_name: str, tool_args: dict | None = None):
    await initialize_aviation_tools()
    tool = _aviation_tools.get(tool_name)

    if tool is None:
        available = ", ".join(sorted(_aviation_tools.keys()))
        raise ValueError(
            f"AviationStack tool '{tool_name}' was not found. Available tools: {available or 'none'}"
        )

    return await tool.ainvoke(tool_args or {})