import streamlit as st
from database import WeatherDatabase
from weather_engine import WeatherEngine

# --- Configuration ---
# PASTE YOUR API KEY HERE
API_KEY = "56214746ca0b96560d275110ccafda40"

engine = WeatherEngine(API_KEY)
db = WeatherDatabase()

st.set_page_config(page_title="Meteo-Intelligence", layout="wide")
# --- Hide Streamlit Branding ---
hide_streamlit_style = """
    
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# --- Interface Layout ---
st.title("🌍 AI-Driven Weather Intelligence Dashboard")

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
        col1, col2, col3 = st.columns(3)
        col1.metric("Temperature", f"{dataset['temp']} °C")
        col2.metric("Humidity", f"{dataset['humidity']}%")
        col3.metric("Wind Speed", f"{dataset['wind_speed']} m/s")
        
        st.markdown("---")
        st.subheader("🤖 Live Dynamic Health & Safety Advisory")
        
        # Display Advisories in Columns
        adv_col1, adv_col2 = st.columns(2)
        
        with adv_col1:
            st.warning("**Precautionary Warnings**\n\n" + dataset["suggestions"]["precautions"])
            
        with adv_col2:
            st.info("**Recommended Actions**\n\n" + dataset["suggestions"]["actions"])