from flask import Blueprint, render_template, redirect, url_for, session, request
from backend.app import db, config
from datetime import datetime, timedelta

routes_bp = Blueprint('routes', __name__, template_folder='../templates')

@routes_bp.before_request
def check_sessions():
    """Restricts access to registered operators only, skipping auth and static styles."""
    if request.endpoint and 'auth' not in request.endpoint and 'static' not in request.endpoint:
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))

@routes_bp.route('/')
@routes_bp.route('/dashboard')
def dashboard():
    # Read latest sensor states
    latest_reading = db.fetch_one("SELECT * FROM Sensor_Data ORDER BY recorded_at DESC LIMIT 1")
    # Read weather
    weather = db.fetch_all("SELECT * FROM Weather_Data ORDER BY fetched_at DESC LIMIT 1")
    weather_latest = weather[0] if weather else {"temp": 27.0, "humidity": 60.0, "condition_desc": "Clear Skies", "rain_probability": 0.0}
    # Read alerts
    alerts = db.fetch_all("SELECT * FROM Notifications WHERE is_read = 0 ORDER BY created_at DESC LIMIT 5")
    # Pump Status
    pump = db.fetch_one("SELECT action FROM Pump_Logs ORDER BY logged_at DESC LIMIT 1")
    pump_status = pump['action'] if pump else "STOP"
    
    # Read active crop infections
    infections = db.fetch_all("SELECT * FROM Disease_Results WHERE status = 'Active'")
    crop_health = "Optimal" if not infections else f"Risk: {infections[0]['disease_name']}"

    return render_template('dashboard.html', 
                           sensors=latest_reading, 
                           weather=weather_latest, 
                           alerts=alerts,
                           pump_status=pump_status,
                           crop_health=crop_health)

@routes_bp.route('/monitoring')
def monitoring():
    # Fetch historical readings for graphs
    readings = db.fetch_all("SELECT * FROM Sensor_Data ORDER BY recorded_at DESC LIMIT 20")
    return render_template('monitoring.html', readings=list(reversed(readings)))

@routes_bp.route('/disease_detection')
def disease_detection():
    # Fetch uploaded images & results
    history = db.fetch_all("SELECT * FROM Disease_Results ORDER BY detected_at DESC")
    return render_template('disease_detection.html', history=history)

@routes_bp.route('/weather')
def weather():
    weather_data = db.fetch_all("SELECT * FROM Weather_Data ORDER BY fetched_at DESC LIMIT 10")
    return render_template('weather.html', weather_history=weather_data)

@routes_bp.route('/prediction')
def prediction():
    # Get predictive suggestions
    predictions = db.fetch_all("SELECT * FROM Predictions ORDER BY predicted_at DESC LIMIT 10")
    return render_template('prediction.html', predictions=predictions)

@routes_bp.route('/irrigation')
def irrigation():
    # Load logs and pump settings
    logs = db.fetch_all("SELECT * FROM Pump_Logs ORDER BY logged_at DESC LIMIT 20")
    pump = db.fetch_one("SELECT action FROM Pump_Logs ORDER BY logged_at DESC LIMIT 1")
    pump_status = pump['action'] if pump else "STOP"
    return render_template('irrigation.html', logs=logs, pump_status=pump_status)

@routes_bp.route('/history')
def history():
    d_history = db.fetch_all("SELECT * FROM Sensor_Data ORDER BY recorded_at DESC LIMIT 50")
    return render_template('history.html', history=d_history)

@routes_bp.route('/reports')
def reports():
    logs = db.fetch_all("SELECT * FROM Pump_Logs ORDER BY logged_at DESC LIMIT 30")
    readings = db.fetch_all("SELECT * FROM Sensor_Data ORDER BY recorded_at DESC LIMIT 30")
    return render_template('reports.html', logs=logs, readings=readings)

@routes_bp.route('/settings')
def settings():
    return render_template('settings.html', config=config)
