import requests

def get_weather(city="Bangalore"):
    url = "https://geocoding-api.open-meteo.com/v1/search"  # API endpoint
    geo = requests.get(url, params={"name": city}).json()  # Geocoding request

    latitude = geo["results"][0]["latitude"]
    longitude = geo["results"][0]["longitude"]
    print(f"Coordinates of {city}: Latitude = {latitude}, Longitude = {longitude}")

    weather_url = "https://api.open-meteo.com/v1/forecast" #api endpoint
    weather = requests.get(weather_url, params={"latitude": latitude, "longitude": longitude, "current_weather": "True"}).json()

    temp = weather["current_weather"]["temperature"]
    print(f"Current temperature in {city}: {temp}°C")

get_weather("London")