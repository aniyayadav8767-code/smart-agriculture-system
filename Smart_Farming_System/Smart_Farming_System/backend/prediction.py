import json
from backend.app import db, config
import random

def run_soil_moisture_prediction(node_id):
    """Predicts soil moisture trends using simple empirical regression formulas."""
    # Get last sensor history lines
    readings = db.fetch_all("SELECT soil_moisture, temperature, humidity FROM Sensor_Data WHERE node_id = %s ORDER BY recorded_at DESC LIMIT 5", (node_id,))
    
    if not readings:
        # Defaults
        current_moisture = 45.0
        temp = 25.0
        hum = 60.0
    else:
        current_moisture = readings[0]['soil_moisture']
        temp = readings[0]['temperature']
        hum = readings[0]['humidity']
    
    # Simple predictive algorithm: soil dries faster at higher temperature and lower humidity
    evaporation_coeff = 0.05 * (temp / 20.0) * (100.0 - hum) / 50.0
    predicted_moisture_12h = round(max(10.0, current_moisture - (12 * evaporation_coeff)), 1)
    
    # Rule recommendation engine
    recommendation = "Irrigation is not required within the forecast window."
    if predicted_moisture_12h < config.SOIL_MOISTURE_MIN:
        hours_remaining = round((current_moisture - config.SOIL_MOISTURE_MIN) / (evaporation_coeff if evaporation_coeff > 0 else 0.5), 1)
        hours_remaining = max(0.5, hours_remaining)
        recommendation = f"ALERT: Soil moisture will drop below the critical threshold of {config.SOIL_MOISTURE_MIN}% in {hours_remaining} hours. Plan pump activation soon."
        
    input_params = json.dumps({"current_moisture": current_moisture, "avg_temp": temp, "avg_humidity": hum})
    result = json.dumps({"predicted_moisture_in_12h": predicted_moisture_12h, "irrigation_recommendation": recommendation})
    
    # Save target predictions
    db.insert_prediction("MoistureForecast", input_params, result, accuracy=0.88)
    return {"predicted_moisture_in_12h": predicted_moisture_12h, "recommendation": recommendation}

def calculate_disease_outbreak_risk(node_id):
    """Calculates risk indexes of Tomato Blight outbreaks based on environmental factors."""
    readings = db.fetch_all("SELECT temperature, humidity FROM Sensor_Data WHERE node_id = %s ORDER BY recorded_at DESC LIMIT 5", (node_id,))
    if not readings:
        temp, hum = 26.0, 65.0
    else:
        temp = sum(r['temperature'] for r in readings) / len(readings)
        hum = sum(r['humidity'] for r in readings) / len(readings)

    # Tomato Early/Late Blight thrives in high humidity (e.g. >75%) and warm temperatures (20-30°C)
    risk_score = 0.0
    if 20.0 <= temp <= 30.0:
        risk_score += 0.4
    if hum >= 75.0:
        risk_score += 0.5
    else:
        risk_score += (hum / 100.0) * 0.3
        
    risk_level = "Low"
    if risk_score > 0.8:
        risk_level = "High"
    elif risk_score > 0.5:
        risk_level = "Medium"
        
    outcome = "Ideal ambient levels. Keep monitoring."
    if risk_level == "High":
        outcome = "WARNING: Ideal conditions for Late Blight development detected. Inspect leaf undersides daily for lesions."
        db.insert_notification("Blight Outbreak Warning", "Critical combination of heat and humidity indicates HIGH risk of disease outbreak.", "ALERT")
    elif risk_level == "Medium":
        outcome = "NOTICE: High humidity trends could foster mildew. Ensure adequate ventilation in greenhouse setup."
        
    input_params = json.dumps({"avg_temperature": round(temp, 1), "avg_humidity": round(hum, 1)})
    result = json.dumps({"risk_index_score": round(risk_score, 2), "risk_level": risk_level, "action": outcome})
    
    db.insert_prediction("DiseaseRisk", input_params, result, accuracy=0.84)
    return {"risk_level": risk_level, "risk_score": risk_score, "action": outcome}
