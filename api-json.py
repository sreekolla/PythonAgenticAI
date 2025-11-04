import requests

url = "https://api.open-meteo.com/v1/forecast" #api endpoint
params = {"latitude": 12.97, "longitude": 77.59, "hourly": "temperature_2m"}

response = requests.get(url, params=params) # method = get
print("Status Code:", response.status_code)
print("Response RAW:", response.text)

data = response.json() # parse JSON response
print("Parsed Response:", data)

example_value = data["hourly"]["temperature_2m"][1] # access specific data
print("Example Temperature Value:", example_value)