from flask import Blueprint, jsonify
from backend.app import db
from backend.weather import fetch_external_weather

weather_api_bp = Blueprint('weather_api', __name__)

@weather_api_bp.route('/weather/current', methods=['GET'])
def get_current_weather():
    """Fetches and returns the current weather state."""
    # We call weather fetching script to dynamically load current city weather
    weather = fetch_external_weather()
    return jsonify({
        "status": "success",
        "data": weather
    }), 200

@weather_api_bp.route('/weather/forecast', methods=['GET'])
def get_weather_forecast():
    """Returns stored weather forecast records."""
    forecast = db.fetch_all("SELECT * FROM Weather_Data ORDER BY fetched_at DESC LIMIT 5")
    return jsonify({
        "status": "success",
        "count": len(forecast),
        "data": forecast
    }), 200
