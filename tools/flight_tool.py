
# Example free API usage - AviationStack
import os
import re
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("AVIATIONSTACK_API_KEY")

# Mock flight data for demonstration
MOCK_FLIGHTS = [
    "🛫 Flight AI301 | Airline: Air India | Departure: Delhi (08:00 AM) → Arrival: Tokyo (04:30 PM +1 day) | Duration: 6h 30m | Price: ₹35,000 | Status: Available",
    "🛫 Flight BA205 | Airline: British Airways | Departure: Delhi (02:15 PM) → Arrival: Tokyo (11:45 PM same day) | Duration: 5h 15m | Price: ₹48,000 | Status: Available",
    "🛫 Flight AK412 | Airline: ANA (All Nippon Airways) | Departure: Delhi (10:30 PM) → Arrival: Tokyo (05:00 PM +1 day) | Duration: 6h 45m | Price: ₹42,500 | Status: Available",
    "🛫 Flight SQ025 | Airline: Singapore Airlines | Departure: Delhi (06:00 AM) → Arrival: Tokyo (04:15 PM same day) | Duration: 5h 30m | Price: ₹52,000 | Status: Available",
    "🛫 Flight EK501 | Airline: Emirates | Departure: Delhi (09:00 PM) → Arrival: Tokyo (01:30 PM +1 day) | Duration: 7h 15m | Price: ₹38,000 | Status: Available",
]

def extract_travel_params(query):
    """Extract origin, destination, and dates from user query"""
    print(f"\n📊 [FLIGHT_TOOL] Parsing query: {query}")
    
    cities = {
        "delhi": "DEL", "mumbai": "BOM", "bangalore": "BLR", "hyderabad": "HYD",
        "kolkata": "CCU", "pune": "PNQ", "ahmedabad": "AMD", "jaipur": "JAI"
    }
    
    destinations = {
        "japan": "NRT", "tokyo": "NRT", "paris": "CDG", "dubai": "DXB",
        "bangkok": "BKK", "bali": "DPS", "singapore": "SIN", "london": "LHR",
        "new york": "JFK", "rome": "FCO"
    }
    
    query_lower = query.lower()
    origin = "DEL"
    for city, code in cities.items():
        if city in query_lower:
            origin = code
            break
    
    destination = "NRT"
    for city, code in destinations.items():
        if city in query_lower:
            destination = code
            break
    
    duration_match = re.search(r'(\d+)\s*(?:day|days)', query_lower)
    duration = duration_match.group(1) if duration_match else "7"
    
    print(f"✅ [FLIGHT_TOOL] Extracted: Origin={origin}, Destination={destination}, Duration={duration} days")
    return origin, destination, duration

def use_mock_data():
    """Return sample flight data"""
    print(f"📋 [FLIGHT_TOOL] Using mock flight data (5 options)")
    result = "\n\n".join(MOCK_FLIGHTS)
    print(f"✅ [FLIGHT_TOOL] Returned {len(MOCK_FLIGHTS)} mock flights")
    return result

def search_flights(query):
    """Search for flights based on user query"""
    try:
        origin, destination, duration = extract_travel_params(query)
        
        if API_KEY and API_KEY != "your_aviationstack_api_key":
            print(f"🌐 [FLIGHT_TOOL] Fetching from AviationStack API...")
            url = "http://api.aviationstack.com/v1/flights"
            params = {
                "access_key": API_KEY,
                "limit": 5,
                "dep_iata": origin,
                "arr_iata": destination,
            }
            
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            flights = []
            
            if "data" in data and len(data["data"]) > 0:
                print(f"✅ [FLIGHT_TOOL] Found {len(data['data'])} flights from API")
                for flight in data["data"][:5]:
                    airline = flight.get("airline", {}).get("name", "Unknown")
                    departure = flight.get("departure", {}).get("airport", "Unknown")
                    arrival = flight.get("arrival", {}).get("airport", "Unknown")
                    status = flight.get("flight_status", "Unknown")
                    flights.append(f"🛫 {airline} | Departure: {departure} → Arrival: {arrival} | Status: {status}")
                
                return "\n\n".join(flights) if flights else use_mock_data()
            else:
                print(f"⚠️ [FLIGHT_TOOL] API returned no data, using mock data...")
                return use_mock_data()
        else:
            print(f"⚠️ [FLIGHT_TOOL] API Key not configured, using mock data...")
            return use_mock_data()
    
    except requests.exceptions.Timeout:
        print(f"⚠️ [FLIGHT_TOOL] API request timed out, using mock data...")
        return use_mock_data()
    except Exception as e:
        print(f"❌ [FLIGHT_TOOL] Error: {str(e)}, using mock data...")
        return use_mock_data()