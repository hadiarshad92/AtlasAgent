from langchain_core.messages import AIMessage
from state.travel_state import TravelState
from tools.flight_mcp_tool import aviation_mcp_call
from tools.destination_helper import extract_destination


async def flight_agent(state: TravelState):
    query = state["user_query"]
    destination = extract_destination(query)

    # Replace "get_flights" with the exact tool name listed by get_all_tools()
    # for the aviationstack MCP server if different.
    flight_data = await aviation_mcp_call(
        tool_name="get_flights",
        tool_args={"query": query, "destination": destination},
    )

    return {
        "flight_results": str(flight_data),
        "messages": [AIMessage(content="Flight results fetched via MCP.")],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }