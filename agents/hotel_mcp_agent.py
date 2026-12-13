from langchain_core.messages import AIMessage
from state.travel_state import TravelState
from tools.destination_helper import extract_destination
from tools.tavily_mcp_tool import tavily_mcp_search


async def hotel_agent(state: TravelState):
    destination = extract_destination(state["user_query"])
    search_query = f"Best hotels in {destination} — {state['user_query']}" if destination else f"Best hotels for {state['user_query']}"

    hotel_results = await tavily_mcp_search(search_query)

    return {
        "hotel_results": str(hotel_results),
        "messages": [AIMessage(content="Hotel information fetched via MCP.")],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }