import requests

def get_weather(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"  # API endpoint
    geo = requests.get(url, params={"name": city}).json()  # Geocoding request

    latitude = geo["results"][0]["latitude"]
    longitude = geo["results"][0]["longitude"]
    print(f"Coordinates of {city}: Latitude = {latitude}, Longitude = {longitude}")

    weather_url = "https://api.open-meteo.com/v1/forecast" #api endpoint
    weather = requests.get(weather_url, params={"latitude": latitude, "longitude": longitude, "current_weather": "True"}).json()
    temp = weather["current_weather"]["temperature"]
    temp_units = weather["current_weather_units"]["temperature"]
    wind_speed = weather['current_weather']['windspeed']
    wind_speed_units = weather["current_weather_units"]["windspeed"]
    print(f"The current temperature in {city} is {temp}{temp_units} with windspeed of {wind_speed} {wind_speed_units}")

get_weather("Tirupati")