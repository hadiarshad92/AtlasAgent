from langchain_core.messages import SystemMessage, HumanMessage
from langchain_groq import ChatGroq
from core.config import GROQ_API_KEY
from state.travel_state import TravelState

llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=GROQ_API_KEY)

def final_agent(state: TravelState):
    prompt = f"""
Generate the final response using:
User Request: {state['user_query']}
Flights: {state['flight_results']}
Hotels: {state['hotel_results']}
Itinerary: {state['itinerary']}

Format into: 1. Trip Summary, 2. Flight Info, 3. Hotels, 4. Itinerary, 5. Budget, 6. Recommendations.
"""
    response = llm.invoke([
        SystemMessage(content="You are a professional AI travel assistant."),
        HumanMessage(content=prompt)
    ])
    return {
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1
    }