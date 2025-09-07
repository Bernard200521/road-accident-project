import requests
import pandas as pd
from datetime import datetime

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

def prepare_input(lat, lon):
    weather = get_weather(lat, lon)
    if weather is None:
        return None

    now = datetime.now()
    year = now.year
    month = now.month

    base_input = {
        "Year": [year],
        "Month": [month],
        "Temperature": [weather["temperature"]],
        "Humidity": [weather["humidity"]],
        "Wind_Speed": [weather["wind_speed"]],
    }

    weather_conditions = ['Clear', 'Cloudy', 'Rainy', 'Stormy', 'Hazy']
    description = weather["weather_description"].lower()
    encoded_conditions = {f"Weather_Conditions_{cond}": [1 if cond.lower() in description else 0] for cond in weather_conditions}

    full_input = {**base_input, **encoded_conditions}
    df_input = pd.DataFrame(full_input)
    return df_input
