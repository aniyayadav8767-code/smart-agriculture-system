from backend.app import db, config
import datetime

def evaluate_irrigation_rules(node_id):
    """Processes rules to determine if automatic pump action is needed."""
    # Fetch current sensor variables
    reading = db.fetch_one("SELECT soil_moisture, light_intensity, water_level FROM Sensor_Data WHERE node_id = %s ORDER BY recorded_at DESC LIMIT 1", (node_id,))
    
    if not reading:
        return "NO_READING"
        
    moisture = reading['soil_moisture']
    water_level = reading['water_level']
    
    # Check if pump is currently turned on
    pump_history = db.fetch_one("SELECT action FROM Pump_Logs WHERE node_id = %s ORDER BY logged_at DESC LIMIT 1", (node_id,))
    is_on = (pump_history['action'] == "START") if pump_history else False
    
    # 1. Critical Water Tank Protection check
    if water_level < config.WATER_LEVEL_MIN:
        if is_on:
            change_pump_state(node_id, "STOP", "RULE_ENGINE")
            db.insert_notification("Pump Blocked: Low Water", "Pump automatically shut down to prevent air-lock. Main supply tank is critically low.", "ALERT")
            return "TANK_EMPTY_SHUTDOWN"
        return "TANK_EMPTY_BLOCK"
        
    # 2. Automated soil limits threshold
    if moisture < config.SOIL_MOISTURE_MIN:
        if not is_on:
            change_pump_state(node_id, "START", "RULE_ENGINE")
            db.insert_notification("Auto-Irrigation Triggered", f"Soil moisture registered at {moisture}% (Min: {config.SOIL_MOISTURE_MIN}%). Pump started.", "INFO")
            return "PUMP_STARTED"
            
    elif moisture >= config.SOIL_MOISTURE_MAX:
        if is_on:
            # Measure duration
            last_start = db.fetch_one("SELECT logged_at FROM Pump_Logs WHERE node_id = %s AND action = 'START' ORDER BY logged_at DESC LIMIT 1", (node_id,))
            duration = 0
            if last_start:
                try:
                    delta = datetime.datetime.now() - datetime.datetime.strptime(last_start['logged_at'], '%Y-%m-%d %H:%M:%S')
                    duration = int(delta.total_seconds())
                except Exception:
                    duration = 300 # Mock duration is 5 mins
            
            change_pump_state(node_id, "STOP", "RULE_ENGINE", duration)
            db.insert_notification("Auto-Irrigation Finished", f"Soil moisture restored to {moisture}% (Max: {config.SOIL_MOISTURE_MAX}%). Pump stopped.", "INFO")
            return "PUMP_STOPPED"
            
    return "NO_ACTION"

def change_pump_state(node_id, action, source, duration=0):
    """Saves pump control action event in the base Pump_Logs table."""
    db.insert_pump_log(node_id, action, source, duration)
    return True
