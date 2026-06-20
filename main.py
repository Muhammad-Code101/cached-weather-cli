import requests
from functools import lru_cache


cities = {
    "Islamabad": (33.72, 73.04),
    "Karachi":   (24.86, 67.01),
    "Lahore":    (31.55, 74.35),
    "Peshawar":  (34.01, 71.57),
    "Quetta":    (30.18, 67.00)
}

@lru_cache(maxsize=None)
def fetch_weather(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    response = requests.get(url)
    data = response.json()
    return data["current_weather"]

def get_condition(code):
    if code == 0: return "Clear sky"
    elif code in [1, 2, 3]: return "Cloudy"
    elif code in [51, 53, 55]: return "Drizzly"
    elif code in [61, 63, 65]: return "Rain"
    elif code in [71, 73, 75]: return "Snow"
    elif code in [91, 93, 95]: return "Thunderstorm"
    else: return "Unknown"

while True:
    city = input("Enter city name: ")
    if city == "quit":
        break
    if city not in cities:
        print("City not found")
    else:
        lat, lon = cities[city]
        weather = fetch_weather(lat, lon)
        print(f"\nTemperature: {weather['temperature']} *C")
        print(f"Windspeed: {weather['windspeed']}km/h")
        print(f"Condition: {get_condition(weather['weathercode'])}")
        print(f"Cache info: {fetch_weather.cache_info()}\n")