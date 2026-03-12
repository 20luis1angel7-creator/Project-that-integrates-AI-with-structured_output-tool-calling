import ollama
from tools import get_weather
import json


city = input("Enter a city: ")

# Tool calling (manual simulation)
weather_data = get_weather(city)

print("\nWeather tool result:")
print(weather_data)


prompt = f"""
You are an AI assistant.

Using the weather information below, recommend an outfit.

Weather data:
{weather_data}

Return ONLY a JSON with this structure:

{{
 "city": "",
 "temperature": "",
 "condition": "",
 "recommended_outfit": [],
 "accessories": [],
 "notes": ""
}}
"""


response = ollama.chat(
    model="qwen2.5",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\nAI Response:")
print(response["message"]["content"])