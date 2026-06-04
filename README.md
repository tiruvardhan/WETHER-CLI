# 🌤️ Weather CLI

A command-line weather tool built with Python, OpenWeatherMap API, and Rich.

## Setup

1. Clone the repo
2. Create a virtual environment:
   python -m venv venv
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Add your API key:
   Create a .env file:
   OPENWEATHER_API_KEY=your_key_here

## Usage

# Current weather
python weather.py --city London

# In Fahrenheit
python weather.py --city "New York" --units imperial

# 24-hour forecast
python weather.py --city Tokyo --forecast

## Tech
- Python requests — HTTP API calls
- python-dotenv — secure API key management
- rich — terminal formatting
- OpenWeatherMap API — weather data