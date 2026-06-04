'''
# pip install langgraph langchain langchain-openai langchain-groq langchain-community langchain-tavily psycopg[binary] psycopg_pool python-dotenv tavily-python pip install requests streamlit

# install PostgresSql and create database
CREATE DATABASE langgraph_memory;  ( or open pgadmin4 and create database there )
'''
# LangGraph Multi-Agent Travel Booking System with Long-Term Memory

# main.py

import os
from typing import TypedDict, Annotated
import operator

import psycopg
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.postgres import PostgresSaver
from langchain_core.messages import (
    AnyMessage,
    HumanMessage,
    AIMessage,
    SystemMessage,
)

from langchain_groq import ChatGroq

from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

# State
class TravelState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    user_query: str
    flight_results: str
    hotel_results: str
    itinerary: str
    llm_calls: int

# Flight Agent
def flight_agent(state: TravelState):
    print("\n" + "="*60)
    print("✈️  [AGENT] FLIGHT AGENT STARTING")
    print("="*60)
    try:
        query = state["user_query"]
        print(f"📥 [AGENT] Processing query: {query}")
        flight_data = search_flights(query)
        print(f"✅ [AGENT] Flight data retrieved successfully ({len(flight_data)} chars)")
        return {
            "flight_results": flight_data,
            "messages": [
                AIMessage(content=f"✈️ Flight results fetched - Found available flights for your trip")
            ],
            "llm_calls": state.get("llm_calls", 0) + 1
        }
    except Exception as e:
        print(f"❌ [AGENT] Flight Agent Error: {str(e)}")
        return {
            "flight_results": f"Error fetching flights: {str(e)}",
            "messages": [
                AIMessage(content=f"❌ Error: Failed to fetch flights - {str(e)}")
            ],
            "llm_calls": state.get("llm_calls", 0) + 1
        }

# Hotel Agent
def hotel_agent(state: TravelState):
    print("\n" + "="*60)
    print("🏨 [AGENT] HOTEL AGENT STARTING")
    print("="*60)
    try:
        query = f"Best hotels for {state['user_query']}"
        print(f"📥 [AGENT] Searching hotels for: {state['user_query']}")
        hotel_results = tavily_search(query)
        print(f"✅ [AGENT] Hotel data retrieved successfully ({len(hotel_results)} chars)")
        return {
            "hotel_results": hotel_results,
            "messages": [
                AIMessage(content="🏨 Hotel information fetched - Top options available")
            ],
            "llm_calls": state.get("llm_calls", 0) + 1
        }
    except Exception as e:
        print(f"❌ [AGENT] Hotel Agent Error: {str(e)}")
        return {
            "hotel_results": f"Error fetching hotels: {str(e)}",
            "messages": [
                AIMessage(content=f"❌ Error: Failed to fetch hotels - {str(e)}")
            ],
            "llm_calls": state.get("llm_calls", 0) + 1
        }

# Itinerary Agent
def itinerary_agent(state: TravelState):
    print("\n" + "="*60)
    print("🗓️  [AGENT] ITINERARY AGENT STARTING")
    print("="*60)
    try:
        print(f"📥 [AGENT] Creating itinerary...")
        print(f"   - Flights available: {len(state.get('flight_results', ''))} chars")
        print(f"   - Hotels available: {len(state.get('hotel_results', ''))} chars")
        
        prompt = f"""
        Create a detailed and comprehensive travel itinerary.
        
        User Query:
        {state['user_query']}

        Flight Results:
        {state['flight_results']}

        Hotel Results:
        {state['hotel_results']}
        
        Please create a day-by-day itinerary including:
        - Flight details and timing
        - Hotel check-in/out
        - Local attractions and sightseeing
        - Budget breakdown
        - Tips and recommendations
        """

        print(f"🧠 [AGENT] Calling LLM (Groq) to generate itinerary...")
        response = llm.invoke([
            SystemMessage(
                content="You are an expert travel planner with extensive knowledge of destinations worldwide. Create detailed, practical, and budget-conscious itineraries."
            ),
            HumanMessage(content=prompt)
        ])
        
        itinerary_content = response.content
        print(f"✅ [AGENT] Itinerary generated successfully ({len(itinerary_content)} chars)")

        return {
            "itinerary": itinerary_content,
            "messages": [response],
            "llm_calls": state.get("llm_calls", 0) + 1
        }
    except Exception as e:
        print(f"❌ [AGENT] Itinerary Agent Error: {str(e)}")
        return {
            "itinerary": f"Error generating itinerary: {str(e)}",
            "messages": [AIMessage(content=f"❌ Error: Failed to generate itinerary - {str(e)}")],
            "llm_calls": state.get("llm_calls", 0) + 1
        }

# Final Response Agent
def final_agent(state: TravelState):
    print("\n" + "="*60)
    print("🧠 [AGENT] FINAL RESPONSE AGENT STARTING")
    print("="*60)
    try:
        print(f"📥 [AGENT] Compiling final travel plan...")
        
        final_prompt = f"""
        Generate a comprehensive and well-formatted final travel response that combines all information.
        
        Flights:
        {state['flight_results']}

        Hotels:
        {state['hotel_results']}

        Itinerary:
        {state['itinerary']}
        
        Please provide a final summary that includes:
        1. Quick overview of the trip
        2. Recommended flight option with price
        3. Recommended hotel with description
        4. Key day-by-day schedule
        5. Total estimated cost and budget breakdown
        6. Important travel tips
        7. Booking recommendations
        """

        print(f"🧠 [AGENT] Calling LLM to generate final response...")
        response = llm.invoke([
            SystemMessage(
                content="You are a professional travel consultant. Generate a polished, well-organized final travel plan that summarizes everything clearly."
            ),
            HumanMessage(content=final_prompt)
        ])
        
        final_content = response.content
        print(f"✅ [AGENT] Final response generated successfully ({len(final_content)} chars)")
        print("\n" + "="*60)
        print("✅ [SYSTEM] ALL AGENTS COMPLETED SUCCESSFULLY")
        print("="*60)

        return {
            "messages": [response],
            "llm_calls": state.get("llm_calls", 0) + 1
        }
    except Exception as e:
        print(f"❌ [AGENT] Final Agent Error: {str(e)}")
        return {
            "messages": [AIMessage(content=f"❌ Error: Failed to generate final response - {str(e)}")],
            "llm_calls": state.get("llm_calls", 0) + 1
        }


graph = StateGraph(TravelState)

graph.add_node("flight_agent", flight_agent)
graph.add_node("hotel_agent", hotel_agent)
graph.add_node("itinerary_agent", itinerary_agent)
graph.add_node("final_agent", final_agent)

graph.add_edge(START, "flight_agent")
graph.add_edge("flight_agent", "hotel_agent")
graph.add_edge("hotel_agent", "itinerary_agent")
graph.add_edge("itinerary_agent", "final_agent")
graph.add_edge("final_agent", END)


# Persistent connection so both CLI and Streamlit can share the compiled app
_conn = psycopg.connect(DATABASE_URL)
checkpointer = PostgresSaver(_conn)
checkpointer.setup()

app = graph.compile(checkpointer=checkpointer)


if __name__ == "__main__":
    print("\n" + "🚀"*30)
    print("🚀 AI TRAVEL PLANNING SYSTEM - MULTI-AGENT START 🚀")
    print("🚀"*30)
    
    config = {
        "configurable": {
            "thread_id": "user_aarohi"
        }
    }

    user_input = input("\n📝 Enter travel request: ")
    
    print("\n" + "="*60)
    print("📋 PROCESSING YOUR REQUEST")
    print("="*60)
    print(f"Query: {user_input}")
    print(f"Thread ID: {config['configurable']['thread_id']}")
    print("="*60)

    result = app.invoke(
        {
            "messages": [
                HumanMessage(content=user_input)
            ],
            "user_query": user_input,
            "flight_results": "",
            "hotel_results": "",
            "itinerary": "",
            "llm_calls": 0
        },
        config=config
    )

    print("\n" + "="*60)
    print("🎉 FINAL TRAVEL PLAN GENERATED")
    print("="*60 + "\n")

    for msg in result["messages"]:
        print(msg.content)
    
    print("\n" + "="*60)
    print(f"📊 Statistics: {result.get('llm_calls', 0)} LLM calls made")
    print("="*60 + "\n")
