import os
import requests
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv()

mcp = FastMCP()

weatherapi_key = os.getenv("weatherapi_key")
weatherapi_url = os.getenv("weatherapi_url")


@mcp.tool()
def get_weather(city:str) -> str:
    """
    Fetch the current weather from OpenWeatherMap API for a given city
    """
    try:
        params = {
            "q": city,
            "appid": weatherapi_key,
            "units": "metric",
        }
        response = requests.get(weatherapi_url, params=params)
        data = response.json()

        if response.status_code != 200 or "weather" not in data:
            return f"Could not fetch the weather for {city}"

        desc = data["weather"][0]["description"].capitalize()
        temp = data["main"]["temp"]
        location = data["name"]
        return f"{location}: {desc}, {temp}*C"
    except Exception as e:
        return f"Error fetching weather: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport = "stdio")
