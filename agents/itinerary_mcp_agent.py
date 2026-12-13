from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from core.config import GROQ_API_KEY
from state.travel_state import TravelState

llm = ChatGroq(model="openai/gpt-oss-120b", api_key=GROQ_API_KEY)


async def itinerary_agent(state: TravelState):
    prompt = f"""
Create a complete travel itinerary based on:
User Query: {state['user_query']}
Flight Results: {state['flight_results']}
Hotel Results: {state['hotel_results']}
"""
    response = await llm.ainvoke([
        SystemMessage(content="You are an expert travel planner."),
        HumanMessage(content=prompt),
    ])
    return {
        "itinerary": response.content,
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }