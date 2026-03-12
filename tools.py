def get_weather(city: str):
    """
    Fake weather tool that returns weather data for a city.
    This simulates calling an external weather API.
    """

    weather_database = {
        "Santiago": {
            "temperature": 30,
            "condition": "sunny"
        },
        "Santo Domingo": {
            "temperature": 32,
            "condition": "sunny"
        },
        "Jarabacoa": {
            "temperature": 22,
            "condition": "cloudy"
        },
        "New York": {
            "temperature": 10,
            "condition": "cold"
        }
    }

    # If city exists in our fake database
    if city in weather_database:
        data = weather_database[city]

        return {
            "city": city,
            "temperature": data["temperature"],
            "condition": data["condition"]
        }

    # Default weather if city not found
    return {
        "city": city,
        "temperature": 25,
        "condition": "unknown"
    }