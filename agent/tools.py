import os
import requests
from langchain_core.tools import tool
from utils.config import WEATHER_API_KEY
from langchain_core.tools import tool
from .memory import memory_store

@tool
def fetch_weather(city: str) -> str:
    """Get the current weather for a given city."""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    resp = requests.get(url)

    if resp.status_code == 200:
        data = resp.json()
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        return f"{city}: {temp}°C, {description}"

    return f"Could not fetch weather data for {city}."

@tool
def fetch_forecast(city: str, days: int = 3) -> str:
    """Get weather forecast for a city (using OpenWeatherMap)."""
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={WEATHER_API_KEY}&units=metric"
    resp = requests.get(url)

    if resp.status_code != 200:
        return f"Could not fetch forecast for {city}."

    data = resp.json()
    forecasts = []
    for item in data["list"][:days * 8:8]:  # approx. one per day
        date = item["dt_txt"].split(" ")[0]
        temp = item["main"]["temp"]
        desc = item["weather"][0]["description"]
        forecasts.append(f"{date}: {temp}°C, {desc}")

    return f"Forecast for {city}:\n" + "\n".join(forecasts)



@tool
def remember_city(city: str):
    """Save the last mentioned city."""
    memory_store.set_city(city)
    return f"Remembered {city}"

@tool
def recall_city() -> str:
    """Get the last remembered city."""
    return memory_store.get_city()
