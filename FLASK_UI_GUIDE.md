# 🚀 Flask Neon UI - AI Travel Planning System

## 📋 Overview

Professional Flask web application with **modern neon-themed UI** for the AI Travel Planning System. 

### ✨ Features

- **Modern Neon Design** - Cyberpunk-inspired UI with glitch effects
- **Multi-Agent Backend** - 4 specialized AI agents (Flight, Hotel, Itinerary, Final)
- **Real-time API Integration** - Live flight and hotel search
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Professional Animations** - Smooth transitions and glowing effects
- **Dark Mode** - Eye-friendly dark theme throughout
- **Download Functionality** - Export plans as text files

---

## 🎨 UI Components

### Navigation Bar
- Fixed header with neon cyan border
- Smooth hover effects
- Quick navigation links

### Hero Section
- Large animated title with glitch effect
- Call-to-action button
- Animated neon lines

### Features Section
- 4 feature cards with hover animations
- Icon-based design
- Color-coded borders

### Agents Showcase
- 4 agent cards (Flight, Hotel, Itinerary, Final)
- Individual neon colors
- Feature highlights

### Travel Planner
- Left side: Input area with quick suggestions
- Right side: Results display
- Loading state with progress bar
- Error handling with dismissible alerts

### Results Cards
- Organized agent outputs
- Syntax highlighting for content
- Expandable sections
- Download button

### Footer
- Social links
- Quick information
- Contact section

---

## 🛠️ Installation

### 1. Install Dependencies

```bash
pip install -r requirements_flask.txt
```

Or individually:

```bash
pip install flask flask-cors langchain langchain-groq langchain-community langchain-tavily tavily-python python-dotenv requests
```

### 2. Verify Environment Setup

Create `.env` file with your API keys:

```
GROQ_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here
AVIATIONSTACK_API_KEY=your_key_here
```

### 3. File Structure

```
project/
├── app.py                          # Flask application
├── templates/
│   └── index.html                  # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css              # Neon styling
│   └── js/
│       └── script.js              # Frontend logic
├── tools/
│   ├── flight_tool.py
│   ├── tavily_tool.py
│   └── ...
├── requirements_flask.txt
└── .env
```

---

## 🚀 Running the Application

### Start Flask Server

```bash
python app.py
```

You should see:

```
🚀 AI TRAVEL PLANNING SYSTEM - FLASK SERVER STARTING 🚀
📍 Access the application at: http://localhost:5000
🔗 API endpoint: http://localhost:5000/api/plan-trip
```

### Open in Browser

Navigate to: **http://localhost:5000**

---

## 🎯 How to Use

### 1. Enter Travel Request
- Type your travel query in the textarea
- Example: "Plan a 7-day Japan trip with flights and hotels under 2 lakhs"

### 2. Quick Suggestions
- Click any destination button to auto-fill the query
- Available destinations: Tokyo, Paris, Bangkok, Dubai, Rome, Singapore

### 3. Generate Plan
- Click "Generate Plan" button
- Watch the progress bar fill as agents process your request
- Results appear on the right side in real-time

### 4. View Results
Four cards display:
- ✈️ **Flights** - Available flight options
- 🏨 **Hotels** - Hotel recommendations
- 🗓️ **Itinerary** - Day-by-day schedule
- 🧠 **Final Plan** - Complete summary with recommendations

### 5. Download Plan
- Click "Download Plan" button
- Saves as text file with timestamp

---

## 🎨 Neon Colors

| Color | Hex | Usage |
|-------|-----|-------|
| Cyan | #00d4ff | Primary, buttons, borders |
| Pink | #ff006e | Secondary, accents |
| Purple | #b537f2 | Tertiary |
| Green | #39ff14 | Success states |
| Orange | #ff6600 | Warnings |

---

## 📱 Responsive Breakpoints

- **Desktop**: 1400px+ (Full layout)
- **Tablet**: 768px - 1399px (Grid adjusts)
- **Mobile**: Below 768px (Single column)

---

## 🔌 API Endpoints

### Plan Trip
```
POST /api/plan-trip
Content-Type: application/json

Request:
{
  "query": "Plan a 7-day Japan trip..."
}

Response:
{
  "success": true,
  "data": {
    "query": "...",
    "timestamp": "2024-...",
    "agents": {
      "flights": {...},
      "hotels": {...},
      "itinerary": {...},
      "final_plan": {...}
    }
  }
}
```

### Sample Destinations
```
GET /api/sample-destinations

Response:
{
  "destinations": [
    {
      "emoji": "🇯🇵",
      "name": "Tokyo",
      "description": "Modern Japan with temples",
      "suggestion": "..."
    },
    ...
  ]
}
```

### Health Check
```
GET /api/health

Response:
{
  "status": "healthy",
  "timestamp": "2024-..."
}
```

---

## 🎬 JavaScript Features

### Event Handlers
- Form submission with Ctrl+Enter
- Click handlers for buttons
- Keyboard shortcuts (Escape to close error)

### Animations
- Glitch effect on hero title
- Neon glow on hover
- Smooth transitions on cards
- Progress bar animation
- Loading spinner

### Functions
- `planTrip()` - Main API call
- `displayResults()` - Render agent outputs
- `formatText()` - HTML formatting
- `downloadPlan()` - Generate text file
- `simulateProgress()` - Progress bar effect

---

## 🔒 Security Features

- CORS enabled for API calls
- Error handling on all routes
- Input validation
- Secret key configuration
- Environment variable protection

---

## 🐛 Troubleshooting

### 404 Error
- Check URL: http://localhost:5000 (with trailing slash if needed)
- Ensure Flask is running

### API Error
- Verify `.env` file has API keys
- Check internet connection
- Review browser console for errors

### Styling Issues
- Clear browser cache (Ctrl+Shift+Delete)
- Refresh page (Ctrl+F5)
- Check static files are loaded (F12 > Network tab)

### JavaScript Not Working
- Check browser console (F12)
- Verify script.js is loading
- Clear service worker cache

---

## 📊 Performance

- **Load Time**: < 2 seconds
- **First Paint**: < 500ms
- **API Response**: 3-10 seconds (depends on agents)
- **File Sizes**:
  - HTML: ~25KB
  - CSS: ~45KB
  - JS: ~15KB

---

## 🎓 Customization

### Change Colors
Edit `:root` variables in `static/css/style.css`:

```css
:root {
    --neon-cyan: #00d4ff;
    --neon-pink: #ff006e;
    /* ... */
}
```

### Add More Destinations
Edit `/api/sample-destinations` in `app.py`:

```python
{
    "emoji": "🇪🇸",
    "name": "Barcelona",
    "description": "Spain's vibrant city",
    "suggestion": "..."
}
```

### Modify Agent Logic
Edit agent functions in `app.py`:

```python
def flight_agent(user_query):
    # Customize logic here
    pass
```

---

## 🚀 Deployment

### Deploy to Heroku

1. Create `Procfile`:
```
web: python app.py
```

2. Deploy:
```bash
heroku login
heroku create your-app-name
git push heroku main
```

### Deploy to PythonAnywhere

1. Upload files
2. Configure web app
3. Set virtual environment
4. Reload web app

### Deploy to AWS

1. Use Elastic Beanstalk
2. Upload application
3. Configure environment variables
4. Deploy

---

## 📚 Documentation

- **Flask**: https://flask.palletsprojects.com
- **LangChain**: https://python.langchain.com
- **Groq**: https://console.groq.com
- **Tavily**: https://tavily.com

---

## 💡 Tips & Tricks

1. **Faster Loading**: Close browser tabs to reduce memory
2. **Better Results**: Be specific in travel requests
3. **Download Always**: Save important plans immediately
4. **Clear Cache**: If UI looks broken, press Ctrl+Shift+Delete
5. **API Speed**: Results faster during off-peak hours

---

## 📞 Support

Having issues? Try:

1. Check the browser console (F12)
2. Verify API keys in `.env`
3. Restart Flask server
4. Clear browser cache
5. Check internet connection

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🎉 Enjoy Your Beautiful Neon UI!

```
✨ ✈️ 🌍 ✨
AI Travel Planning System
Professional Neon UI
2026
```

**Happy Traveling!** 🚀
