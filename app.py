'''
Flask Application for AI Travel Planning System
Professional Neon UI with Multi-Agent Backend
'''

import os
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_groq import ChatGroq
from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, 
    template_folder='templates',
    static_folder='static'
)

# Configure app
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['JSON_SORT_KEYS'] = False

# LLM Setup
llm = ChatGroq(model="llama-3.3-70b-versatile")

# ============================================================================
# AGENT FUNCTIONS
# ============================================================================

def flight_agent(user_query):
    """Flight Agent - Search for flights"""
    try:
        print(f"\n✈️  [AGENT] FLIGHT AGENT STARTING")
        flight_data = search_flights(user_query)
        return {
            "status": "success",
            "data": flight_data,
            "message": "✈️ Flights fetched successfully"
        }
    except Exception as e:
        return {
            "status": "error",
            "data": str(e),
            "message": f"❌ Flight search failed: {str(e)}"
        }

def hotel_agent(user_query):
    """Hotel Agent - Search for hotels"""
    try:
        print(f"\n🏨 [AGENT] HOTEL AGENT STARTING")
        query = f"Best hotels for {user_query}"
        hotel_data = tavily_search(query)
        return {
            "status": "success",
            "data": hotel_data,
            "message": "🏨 Hotels fetched successfully"
        }
    except Exception as e:
        return {
            "status": "error",
            "data": str(e),
            "message": f"❌ Hotel search failed: {str(e)}"
        }

def itinerary_agent(user_query, flight_results, hotel_results):
    """Itinerary Agent - Create travel itinerary"""
    try:
        print(f"\n🗓️  [AGENT] ITINERARY AGENT STARTING")
        prompt = f"""
        Create a detailed and comprehensive travel itinerary.
        
        User Query: {user_query}
        
        Flight Results: {flight_results}
        
        Hotel Results: {hotel_results}
        
        Please create a day-by-day itinerary including:
        - Flight details and timing
        - Hotel check-in/out
        - Local attractions and sightseeing
        - Budget breakdown
        - Tips and recommendations
        """
        
        response = llm.invoke([
            SystemMessage(content="You are an expert travel planner. Create detailed, practical itineraries."),
            HumanMessage(content=prompt)
        ])
        
        return {
            "status": "success",
            "data": response.content,
            "message": "🗓️ Itinerary created successfully"
        }
    except Exception as e:
        return {
            "status": "error",
            "data": str(e),
            "message": f"❌ Itinerary creation failed: {str(e)}"
        }

def final_agent(user_query, flight_results, hotel_results, itinerary_results):
    """Final Agent - Compile final travel plan"""
    try:
        print(f"\n🧠 [AGENT] FINAL RESPONSE AGENT STARTING")
        final_prompt = f"""
        Generate a comprehensive final travel plan summary.
        
        User Request: {user_query}
        
        Flights: {flight_results}
        
        Hotels: {hotel_results}
        
        Itinerary: {itinerary_results}
        
        Please provide:
        1. Trip overview
        2. Recommended flight with price
        3. Recommended hotel with price
        4. 3-4 day schedule
        5. Total estimated budget
        6. 5 key travel tips
        """
        
        response = llm.invoke([
            SystemMessage(content="You are a professional travel consultant. Generate polished travel plans."),
            HumanMessage(content=final_prompt)
        ])
        
        return {
            "status": "success",
            "data": response.content,
            "message": "🧠 Final plan generated successfully"
        }
    except Exception as e:
        return {
            "status": "error",
            "data": str(e),
            "message": f"❌ Final plan generation failed: {str(e)}"
        }

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/api/plan-trip', methods=['POST'])
def plan_trip():
    """Generate complete travel plan"""
    try:
        data = request.json
        user_query = data.get('query', '').strip()
        
        if not user_query:
            return jsonify({
                "success": False,
                "error": "Please enter a travel request"
            }), 400
        
        # Execute agents in sequence
        results = {
            "query": user_query,
            "timestamp": datetime.now().isoformat(),
            "agents": {}
        }
        
        # 1. Flight Agent
        print("\n" + "="*60)
        print("STARTING AGENT PIPELINE")
        print("="*60)
        
        flight_result = flight_agent(user_query)
        results["agents"]["flights"] = flight_result
        
        if flight_result["status"] != "success":
            return jsonify({
                "success": False,
                "error": flight_result["message"]
            }), 400
        
        # 2. Hotel Agent
        hotel_result = hotel_agent(user_query)
        results["agents"]["hotels"] = hotel_result
        
        if hotel_result["status"] != "success":
            return jsonify({
                "success": False,
                "error": hotel_result["message"]
            }), 400
        
        # 3. Itinerary Agent
        itinerary_result = itinerary_agent(
            user_query,
            flight_result["data"],
            hotel_result["data"]
        )
        results["agents"]["itinerary"] = itinerary_result
        
        if itinerary_result["status"] != "success":
            return jsonify({
                "success": False,
                "error": itinerary_result["message"]
            }), 400
        
        # 4. Final Agent
        final_result = final_agent(
            user_query,
            flight_result["data"],
            hotel_result["data"],
            itinerary_result["data"]
        )
        results["agents"]["final_plan"] = final_result
        
        if final_result["status"] != "success":
            return jsonify({
                "success": False,
                "error": final_result["message"]
            }), 400
        
        print("\n" + "="*60)
        print("✅ ALL AGENTS COMPLETED SUCCESSFULLY")
        print("="*60)
        
        return jsonify({
            "success": True,
            "data": results,
            "message": "✅ Travel plan generated successfully!"
        }), 200
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"Server error: {str(e)}"
        }), 500

@app.route('/api/sample-destinations')
def sample_destinations():
    """Get sample travel destinations"""
    return jsonify({
        "destinations": [
            {
                "emoji": "🇯🇵",
                "name": "Tokyo",
                "description": "Modern Japan with temples",
                "suggestion": "7-day Japan trip including flights, hotels and sightseeing under 2 lakhs"
            },
            {
                "emoji": "🇫🇷",
                "name": "Paris",
                "description": "City of Love",
                "suggestion": "5-day romantic Paris getaway with Eiffel Tower and museums"
            },
            {
                "emoji": "🇹🇭",
                "name": "Bangkok",
                "description": "Exotic Thailand",
                "suggestion": "6-day Bangkok and Phuket beach trip with temples"
            },
            {
                "emoji": "🇦🇪",
                "name": "Dubai",
                "description": "Luxury Desert",
                "suggestion": "4-day Dubai luxury shopping and desert safari trip"
            },
            {
                "emoji": "🇮🇹",
                "name": "Rome",
                "description": "Ancient Italy",
                "suggestion": "5-day Rome and Vatican historical tour with local cuisine"
            },
            {
                "emoji": "🇸🇬",
                "name": "Singapore",
                "description": "Modern Asia",
                "suggestion": "3-day Singapore shopping and Marina Bay experience"
            }
        ]
    })

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Page not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500

# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print("\n" + "🚀"*30)
    print("🚀 AI TRAVEL PLANNING SYSTEM - FLASK SERVER STARTING 🚀")
    print("🚀"*30)
    print("\n📍 Access the application at: http://localhost:5000")
    print("🔗 API endpoint: http://localhost:5000/api/plan-trip\n")
    
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000,
        use_reloader=True
    )
