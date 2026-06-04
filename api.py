import requests
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.openweathermap.org/data/2.5"

def get_current_weather(city, units="metric"):
    API_KEY = os.getenv("OPENWEATHER_API_KEY")

    if not API_KEY:
        raise ValueError("API key not found. Check .env file")
    
    params = {
        "q": city,
        "appid": API_KEY,
        "units": units
    }

    response = requests.get(f"{BASE_URL}/weather",params=params,timeout=10)

    if response.status_code == 401:
        raise Exception("Invalid API key. Check .env")
    elif response.status_code == 404: 
        raise Exception(f"{city} data not found.")
    elif response.status_code !=200:
        raise Exception(f"API error: {response.status_code}-{response.text}")
    
    return response.json()

def get_forecast(city, units="metric"):
    API_KEY = os.getenv("OPENWEATHER_API_KEY")

    params = {
        "q": city,
        "appid": API_KEY,
        "units": units,
        "cnt": 8
    }

    response = requests.get(f"{BASE_URL}/forecast",params=params,timeout=10)

    if response.status_code == 404: 
        raise Exception(f"{city} data not found")
    if response.status_code != 200:
        raise Exception(f"API error: {response.status_code} - {response.text}")
    
    return response.json()

