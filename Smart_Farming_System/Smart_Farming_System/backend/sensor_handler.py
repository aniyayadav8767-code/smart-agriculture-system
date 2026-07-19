from backend.app import db, config
from backend.irrigation import evaluate_irrigation_rules
from backend.prediction import run_soil_moisture_prediction, calculate_disease_outbreak_risk

def process_sensor_payload(payload):
    """Processes incoming sensor readings, runs alerts, and updates prediction models."""
    node_id = payload.get('node_id', 'unknown_node')
    temp = float(payload.get('temperature', 0.0))
    hum = float(payload.get('humidity', 0.0))
    moisture = float(payload.get('soil_moisture', 0.0))
    soil_temp = float(payload.get('soil_temperature', 0.0))
    light = float(payload.get('light_intensity', 0.0))
    water_level = float(payload.get('water_level', 100.0))
    
    # Assert constraints
    if not (0.0 <= hum <= 100.0) or not (0.0 <= moisture <= 100.0):
        db.insert_system_log("SENSOR_HANDLER", "WARNING", f"Malformed payload from {node_id}: {payload}")
        return False, "Malformed reading range metrics."

    # Write telemetry to database
    db.insert_sensor_reading(node_id, temp, hum, moisture, soil_temp, light, water_level)
    db.insert_system_log("SENSOR_HANDLER", "INFO", f"Saved sensor values for {node_id}")

    # Threshold checks and warnings
    verify_ambient_thresholds(node_id, temp, hum, moisture, soil_temp, water_level)
    
    # Run irrigation evaluation rules
    evaluate_irrigation_rules(node_id)
    
    # Update AI predictive trends
    run_soil_moisture_prediction(node_id)
    calculate_disease_outbreak_risk(node_id)
    
    return True, "Ingested successfully."

def verify_ambient_thresholds(node, temp, hum, moisture, s_temp, tank):
    """Generates user warnings if sensor readings violate defined environmental constraints."""
    if temp > config.TEMP_MAX:
        db.insert_notification("High Temperature Alert", f"Node '{node}' detected temperature of {temp}°C (Limit: {config.TEMP_MAX}°C). Maintain shade covers.", "WARNING")
    elif temp < config.TEMP_MIN:
        db.insert_notification("Low Temperature warning", f"Node '{node}' detected temperature of {temp}°C (Limit: {config.TEMP_MIN}°C). Heat lamps suggested.", "WARNING")

    if hum > config.HUMIDITY_MAX:
        db.insert_notification("High Humidity Warning", f"Node '{node}' humidity registered at {hum}% (Limit: {config.HUMIDITY_MAX}%). Blight risk heightened.", "WARNING")

    if s_temp > config.SOIL_TEMP_MAX:
        db.insert_notification("Soil Overheating Warning", f"Soil temperature registered at {s_temp}°C (Limit: {config.SOIL_TEMP_MAX}°C). Apply mulch layers.", "WARNING")

    if tank < config.WATER_LEVEL_MIN:
        db.insert_notification("Low Water Supply", f"Water level in reservoir tank dropped to {tank}% (Limit: {config.WATER_LEVEL_MIN}%). Replenish reservoir immediately.", "ALERT")
