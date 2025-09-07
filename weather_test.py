import requests

def get_weather(lat, lon, api_key="aa2c7d2bd1356fe91d2840069b993adc"):
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temperature = data['main']['temp']
        weather_desc = data['weather'][0]['description']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        return {
            "temperature": temperature,
            "weather_description": weather_desc,
            "humidity": humidity,
            "wind_speed": wind_speed
        }
    else:
        print("Failed to get weather data:", response.status_code)
        return None

# Example usage with coordinates for New Delhi
lat = 28.6139
lon = 77.2090

weather = get_weather(lat, lon)
if weather:
    print("Weather Data:")
    print(weather)
else:
    print("Could not retrieve weather data.")
