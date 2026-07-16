import requests

class WeatherEngine:
    def __init__(self, api_key):
        self.api_key = api_key
        # FIXED: Correct REST API endpoint for current weather
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def fetch_weather(self, city_name):
        payload = {'q': city_name, 'appid': self.api_key, 'units': 'metric'}
        try:
            response = requests.get(self.base_url, params=payload, timeout=10)
            if response.status_code == 200:
                data = response.json()
                parsed_data = {
                    "city": data["name"],
                    "country": data["sys"]["country"],
                    "temp": data["main"]["temp"],
                    "humidity": data["main"]["humidity"],
                    "wind_speed": data["wind"]["speed"],
                    "description": data["weather"][0]["description"].lower(),
                    "condition_id": data["weather"][0]["id"]
                }
                parsed_data["suggestions"] = self.generate_advisory(parsed_data)
                return parsed_data
            elif response.status_code == 404:
                return {"error": "City footprint not found. Check spelling."}
            else:
                return {"error": f"API Server Error: {response.status_code}"}
        except requests.exceptions.RequestException:
            return {"error": "Network link failure. Verify connection."}

    def generate_advisory(self, data):
        temp = data["temp"]
        wind = data["wind_speed"]
        desc = data["description"]
        cond_id = data["condition_id"]
        
        precautions = []
        actions = []

        if cond_id >= 200 and cond_id < 300: 
            precautions.extend(["Stay indoors away from electrical lines.", "Unplug sensitive home appliances."])
            actions.extend(["Postpone outdoor commutes immediately.", "Secure loose exterior items."])
        # Drizzle and Light Rain (Codes 300 to 501)
        elif cond_id >= 300 and cond_id <= 501: 
            precautions.extend(["Road friction reduced. Reduce driving speed.", "Carry an umbrella or waterproofing gear."])
            actions.extend(["Keep electronics sealed.", "Normal outdoor commutes can proceed with caution."])
            
        # Heavy, Extreme, or Freezing Rain (Codes 502 to 531)
        elif cond_id >= 502 and cond_id <= 531:
            precautions.extend(["HEAVY RAIN DETECTED. Severe visibility reduction.", "High risk of hydroplaning on highways."])
            actions.extend(["Check localized urban flash-flooding alerts immediately.", "Move vehicles to higher ground if in flood zones."])
        elif cond_id >= 600 and cond_id < 700: 
            precautions.extend(["Black ice hazard on roads. Walk carefully.", "Layer insulating clothing structures."])
            actions.extend(["Clear primary exhaust vents.", "Activate vehicular thermal defrosters."])
        elif cond_id == 741: 
            precautions.extend(["Visibility severely degraded.", "Maintain high braking distances."])
            actions.extend(["Activate vehicular low-beam fog lights.", "Avoid high-speed express lanes."])

        if temp >= 35:
            precautions.extend(["High risk of heat exhaustion/stroke.", "Avoid open sunlight exposure between 11 AM - 4 PM."])
            actions.extend(["Increase fluid and electrolyte intake.", "Set cooling systems to optimal levels."])
        elif temp <= 5:
            precautions.extend(["Hypothermia exposure window active.", "Protect vulnerable extremities."])
            actions.extend(["Minimize continuous outdoor exposure.", "Monitor indoor heating ventilation safety."])

        if wind >= 15:
            precautions.extend(["High wind gusts. Risk of falling debris.", "Avoid standing near unanchored structures."])
            actions.extend(["Secure windows and balcony glass panels.", "Drive high-profile vehicles with extra care."])

        if not precautions:
            precautions.append("Weather metrics are within nominal comfort baselines.")
            actions.append("No active weather alerts. Proceed with standard scheduled tasks.")

        return {
            "precautions": "\n".join([f"⚠️ {p}" for p in precautions]),
            "actions": "\n".join([f"✅ {a}" for a in actions])
        }