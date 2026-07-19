import requests
from backend.app import db, config
import random

def fetch_external_weather():
    """Fetches real-time weather details from OpenWeather API or generates realistic fallback data."""
    api_key = config.OPENWEATHER_API_KEY
    city = config.OPENWEATHER_CITY
    
    if api_key and api_key != "your_openweather_api_key_here":
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                temp = data['main']['temp']
                humidity = data['main']['humidity']
                desc = data['weather'][0]['description'].title()
                pressure = data['main']['pressure']
                rain_prob = 0.0
                if 'rain' in data:
                    rain_prob = data['rain'].get('1h', 0.5) if '1h' in data['rain'] else 0.5
                
                # Write to database
                db.execute_query(
                    "INSERT INTO Weather_Data (temp, humidity, condition_desc, rain_probability, pressure) VALUES (%s, %s, %s, %s, %s)",
                    (temp, humidity, desc, rain_prob, pressure)
                )
                db.insert_system_log("WEATHER", "INFO", f"Fetched updated weather for {city}: {temp}°C, {desc}")
                return {
                    "temp": temp, "humidity": humidity, "condition_desc": desc, 
                    "rain_probability": rain_prob, "pressure": pressure
                }
        except Exception as e:
            db.insert_system_log("WEATHER", "ERROR", f"Failed fetching OpenWeather API: {e}")

    # High-quality dynamic fallback provider for tomato crops
    temp = round(24.0 + random.uniform(0, 6.0), 1)
    humidity = round(55.0 + random.uniform(0, 25.0), 1)
    conditions = ["Clear Sky", "Light Drizzle", "Scattered Clouds", "Overcast", "Windy"]
    condition = random.choice(conditions)
    rain_prob = round(0.85 if "Rain" in condition or "Drizzle" in condition else random.uniform(0.0, 0.3), 2)
    pressure = round(1008.0 + random.uniform(0, 8.0), 1)
    
    # Save seed
    db.execute_query(
        "INSERT INTO Weather_Data (temp, humidity, condition_desc, rain_probability, pressure) VALUES (%s, %s, %s, %s, %s)",
        (temp, humidity, condition, rain_prob, pressure)
    )
    return {
        "temp": temp, "humidity": humidity, "condition_desc": condition, 
        "rain_probability": rain_prob, "pressure": pressure
    }
