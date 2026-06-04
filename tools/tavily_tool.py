from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

# https://www.tavily.com/ 
# Signup and login, On dashboard- > under api keys you will see the default key.
# Use that or click on + to create new one. Then save it in .env file

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

# Mock hotel data for demonstration
MOCK_HOTELS = [
    {"title": "Shinjuku Prince Hotel - Tokyo", "url": "example.com", "content": "Luxury 5-star hotel in the heart of Shinjuku with 4.8 star rating. Features include spa, restaurants, and rooftop views. Price: ₹8,500/night"},
    {"title": "Hotel Metropolitan Tokyo", "url": "example.com", "content": "Premium 4-star hotel with excellent amenities and service. Central location with easy access to attractions. Price: ₹6,200/night"},
    {"title": "Mitsui Garden Hotel Shibuya", "url": "example.com", "content": "Modern 4-star hotel in trendy Shibuya district. Stylish rooms and contemporary design. Price: ₹5,800/night"},
    {"title": "APA Hotel Shinjuku Kabukicho Tower", "url": "example.com", "content": "Budget-friendly 3-star option with good facilities in Shinjuku. Price: ₹3,500/night"},
    {"title": "Richmond Hotel Premier Asakusa", "url": "example.com", "content": "Charming 4-star hotel near historic Senso-ji Temple. Traditional meets modern design. Price: ₹4,500/night"},
]

def tavily_search(query):
    """Search for travel information using Tavily"""
    print(f"\n📍 [TAVILY_TOOL] Searching for: {query}")
    
    try:
        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key or api_key == "your_tavily_api_key":
            print(f"⚠️ [TAVILY_TOOL] API Key not configured, using mock data...")
            return use_mock_hotels()
        
        print(f"🌐 [TAVILY_TOOL] Fetching from Tavily API...")
        response = client.search(
            query=query,
            max_results=5
        )
        
        results = []
        if response.get("results"):
            print(f"✅ [TAVILY_TOOL] Found {len(response['results'])} results from API")
            for i, r in enumerate(response["results"], 1):
                title   = r.get("title", "Unknown")
                url     = r.get("url", "")
                snippet = r.get("content", "").strip()
                if len(snippet) > 300:
                    snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

                results.append(f"{i}. **{title}**\n   {url}\n   {snippet}")
            
            return "\n\n".join(results) if results else use_mock_hotels()
        else:
            print(f"⚠️ [TAVILY_TOOL] API returned no results, using mock data...")
            return use_mock_hotels()
    
    except Exception as e:
        print(f"❌ [TAVILY_TOOL] Error: {str(e)}, using mock data...")
        return use_mock_hotels()

def use_mock_hotels():
    """Return sample hotel data"""
    print(f"📋 [TAVILY_TOOL] Using mock hotel data (5 options)")
    results = []
    for i, hotel in enumerate(MOCK_HOTELS, 1):
        results.append(f"{i}. **{hotel['title']}**\n   {hotel['url']}\n   {hotel['content']}")
    result = "\n\n".join(results)
    print(f"✅ [TAVILY_TOOL] Returned {len(MOCK_HOTELS)} mock hotels")
    return result
    
    
    
