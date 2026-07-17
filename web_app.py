import streamlit as st
import requests
from database import WeatherDatabase
from weather_engine import WeatherEngine
from ml_engine import WeatherPredictor

# --- Configuration ---
# Pulls your secure key from Streamlit Cloud Secrets
API_KEY = "56214746ca0b96560d275110ccafda40"

engine = WeatherEngine(API_KEY)
predictor = WeatherPredictor()
db = WeatherDatabase()

st.set_page_config(page_title="Meteo-Intelligence", page_icon="🌍", layout="wide")

# --- Hide Streamlit Branding ---
hide_streamlit_style = """
    
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# --- NEW: IP Geolocation Function ---
@st.cache_data(ttl=3600) # Caches the location for 1 hour so it runs fast
def get_local_city():
    try:
        response = requests.get("https://ipinfo.io/json", timeout=5)
        return response.json().get("city")
    except:
        return None

# --- Interface Layout ---
st.title("🌍 AI-Driven Weather Intelligence Dashboard")

# --- Auto-Detect Local Weather Section ---
local_city = get_local_city()
if local_city:
    local_data = engine.fetch_weather(local_city)
    if "error" not in local_data:
        st.info(f"📍 **Auto-Detected Location ({local_city}):** The current trend is {local_data['temp']}°C with {local_data['description'].title()}.")
    else:
        st.caption("📍 Local weather currently unavailable.")

st.markdown("---")

# Sidebar for Search History
with st.sidebar:
    st.header("Recent Searches")
    history = db.get_recent_searches()
    for row in history:
        st.write(f"**{row[0]}** - {row[1]}°C")
        st.caption(f"{row[2].title()} | {row[3].split()[1]}")
        st.divider()

# Main Search Input
city = st.text_input("Enter target city...", placeholder="e.g., London, Tokyo, Mumbai")

if st.button("Analyze Telemetry") and city:
    dataset = engine.fetch_weather(city)
    
    if "error" in dataset:
        st.error(dataset["error"])
    else:
        # Log to your SQLite database
        db.log_search(dataset["city"], dataset["temp"], dataset["humidity"], dataset["wind_speed"], dataset["description"])
        
        st.success(f"Target Acquired: {dataset['city']}, {dataset['country']}")
        
        # Display Metrics in Columns
        # Generate ML Prediction
        ml_forecast = predictor.predict_tomorrow(dataset['temp'], dataset['humidity'])
        
        # Display Metrics in Columns
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Temperature", f"{dataset['temp']} °C")
        col2.metric("Humidity", f"{dataset['humidity']}%")
        col3.metric("Wind Speed", f"{dataset['wind_speed']} m/s")
        col4.metric("🤖 AI Forecast (24h)", f"{ml_forecast} °C")
        
        st.markdown("---")
        st.subheader("🤖 Live Dynamic Health & Safety Advisory")
        
        # Display Advisories in Columns
        adv_col1, adv_col2 = st.columns(2)
        
        with adv_col1:
            st.warning("**Precautionary Warnings**\n\n" + dataset["suggestions"]["precautions"])
            
        with adv_col2:
            st.info("**Recommended Actions**\n\n" + dataset["suggestions"]["actions"])