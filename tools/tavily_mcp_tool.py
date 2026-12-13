from core.mcp_client import client

_search_tool = None


async def initialize_tavily_mcp():
    global _search_tool
    if _search_tool is not None:
        return

    tools = await client.get_tools(server_name="tavily")
    tools_by_name = {tool.name: tool for tool in tools}
    _search_tool = tools_by_name.get("tavily_search")

    if _search_tool is None:
        available = ", ".join(tools_by_name.keys())
        raise RuntimeError(
            f"Tavily MCP connected, but 'tavily_search' was not found. Available tools: {available or 'none'}"
        )


async def tavily_mcp_search(query: str):
    await initialize_tavily_mcp()
    return await _search_tool.ainvoke({"query": query})