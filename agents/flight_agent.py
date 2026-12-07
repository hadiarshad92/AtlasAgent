from langchain_core.messages import AIMessage
from tools.flight_tool import search_flights
from state.travel_state import TravelState

def flight_agent(state: TravelState):
    flight_data = search_flights(state["user_query"])
    return {
        "flight_results": flight_data,
        "messages": [AIMessage(content="Flight results fetched.")],
        "llm_calls": state.get("llm_calls", 0) + 1
    }