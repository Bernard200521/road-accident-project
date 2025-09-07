import streamlit as st
import pandas as pd
import folium
from folium.plugins import HeatMap
from streamlit_folium import st_folium  # Updated per deprecation warning
import joblib
import requests
import numpy as np

# Load your pre-trained model
model = joblib.load("random_forest_accident_model.pkl")

# Your OpenWeatherMap API key here
OPENWEATHER_API_KEY = "aa2c7d2bd1356fe91d2840069b993adc"

# Function to get weather from OpenWeatherMap API
def get_weather(lat, lon, api_key=OPENWEATHER_API_KEY):
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return {
            "Temperature": data["main"]["temp"],
            "Humidity": data["main"]["humidity"],
            "Wind_Speed": data["wind"]["speed"],
            "Weather_Description": data["weather"][0]["main"],  # e.g., Clouds, Clear, Rain
        }
    else:
        return None

# Function to prepare model input dataframe with correct features
def prepare_input_features(weather_data):
    # Base features your model was trained on - adjust as per your model!
    # This list must exactly match your training features
    base_features = [
        "Temperature", "Humidity", "Wind_Speed",
        "Weather_Conditions_Clear",
        "Weather_Conditions_Clouds",
        "Weather_Conditions_Rain",
        "Weather_Conditions_Drizzle",
        "Weather_Conditions_Thunderstorm",
        "Weather_Conditions_Snow",
        "Weather_Conditions_Mist",
        "Weather_Conditions_Fog",
        "Weather_Conditions_Haze"
    ]
    
    # Create a dict with 0 for all features first
    features = dict.fromkeys(base_features, 0)
    
    # Fill weather numeric data
    features["Temperature"] = weather_data["Temperature"]
    features["Humidity"] = weather_data["Humidity"]
    features["Wind_Speed"] = weather_data["Wind_Speed"]
    
    # Map Weather_Description to dummy variables - example mapping:
    weather_desc = weather_data["Weather_Description"].lower()
    if "clear" in weather_desc:
        features["Weather_Conditions_Clear"] = 1
    elif "cloud" in weather_desc:
        features["Weather_Conditions_Clouds"] = 1
    elif "rain" in weather_desc:
        features["Weather_Conditions_Rain"] = 1
    elif "drizzle" in weather_desc:
        features["Weather_Conditions_Drizzle"] = 1
    elif "thunderstorm" in weather_desc:
        features["Weather_Conditions_Thunderstorm"] = 1
    elif "snow" in weather_desc:
        features["Weather_Conditions_Snow"] = 1
    elif "mist" in weather_desc:
        features["Weather_Conditions_Mist"] = 1
    elif "fog" in weather_desc:
        features["Weather_Conditions_Fog"] = 1
    elif "haze" in weather_desc:
        features["Weather_Conditions_Haze"] = 1

    # Return DataFrame with single row
    return pd.DataFrame([features])

# Streamlit UI
st.title("🛣️ Road Accident Risk & Hotspot Analyzer")
st.markdown("Upload accident & location data, visualize hotspots, and predict accident risk based on live weather.")

# Upload CSVs
accident_file = st.file_uploader("Upload Accident Data CSV", type=["csv"])
location_file = st.file_uploader("Upload Location Data CSV", type=["csv"])

if accident_file and location_file:
    accident_df = pd.read_csv(accident_file)
    location_df = pd.read_csv(location_file)

    # Inspect column names, let user select merge key if needed:
    st.write("Accident Data Columns:", accident_df.columns.tolist())
    st.write("Location Data Columns:", location_df.columns.tolist())

    # Use 'State' as merge key (adjust if needed)
    try:
        merged_df = pd.merge(accident_df, location_df, on="State")
    except Exception as e:
        st.error(f"Error merging data: {e}")
        st.stop()

    # Handle Injuries column - try common names, else default severity
    injury_col_candidates = ["Injured", "Road Accidents - Injured", "Injuries", "Road Accidents - Injured", "Road Accidents - Cases"]
    injury_col = None
    for col in injury_col_candidates:
        if col in merged_df.columns:
            injury_col = col
            break

    if injury_col is None:
        st.warning("Injuries column not found; using default severity score=1")
        merged_df["Severity_Score"] = 1
    else:
        merged_df["Severity_Score"] = merged_df[injury_col].fillna(0)

    # Create hotspot map
    m = folium.Map(location=[22.9734, 78.6569], zoom_start=5)
    heat_data = [
        [row["Latitude"], row["Longitude"], row["Severity_Score"]]
        for idx, row in merged_df.iterrows()
        if not pd.isnull(row["Latitude"]) and not pd.isnull(row["Longitude"])
    ]

    if heat_data:
        HeatMap(heat_data, radius=15).add_to(m)
        st.subheader("🔥 Severity-Weighted Hotspot Map")
        st_folium(m, width=700, height=500)
    else:
        st.info("No valid location data to show heatmap.")

# Real-time accident risk prediction
st.subheader("📍 Real-Time Accident Risk Prediction Using Weather")

lat = st.number_input("Enter Latitude", value=28.6139, format="%.5f")
lon = st.number_input("Enter Longitude", value=77.2090, format="%.5f")

if st.button("Predict Risk"):
    weather = get_weather(lat, lon)
    if weather is None:
        st.error("Failed to retrieve weather data for these coordinates.")
    else:
        st.markdown(f"**Current Weather:** {weather['Weather_Description']}, "
                    f"Temp: {weather['Temperature']} °C, Humidity: {weather['Humidity']}%, Wind Speed: {weather['Wind_Speed']} m/s")

        model_input = prepare_input_features(weather)

        try:
            prediction = model.predict(model_input)[0]
            st.success(f"🧠 Predicted Accident Risk Score: {prediction}")
        except Exception as e:
            st.error(f"Prediction error: {e}")
