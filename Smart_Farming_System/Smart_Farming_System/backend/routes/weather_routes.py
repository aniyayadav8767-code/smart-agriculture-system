from flask import Blueprint, jsonify, request
from backend.services.weather_service import WeatherService
from backend.middleware.auth_middleware import login_required

weather_routes_bp = Blueprint('weather_routes_api', __name__, url_prefix='/api/weather')

@weather_routes_bp.route('', methods=['GET'])
@login_required
def get_latest_weather():
    """Retrieves the latest local weather forecast logs."""
    weather = WeatherService.get_latest_weather()
    if not weather:
        # Standard placeholder responses if database is completely empty
        return jsonify({
            "status": "success",
            "data": {
                "temp": 28.0,
                "humidity": 60.0,
                "condition_desc": "Sunny",
                "rain_probability": 0.0,
                "pressure": 1013.0
            }
        }), 200

    return jsonify({
        "status": "success",
        "data": weather.to_dict()
    }), 200

@weather_routes_bp.route('/history', methods=['GET'])
@login_required
def get_weather_history():
    """Retrieves historical lists of weather updates."""
    limit = request.args.get('limit', 10, type=int)
    history = WeatherService.get_weather_history(limit)
    return jsonify({
        "status": "success",
        "count": len(history),
        "data": [w.to_dict() for w in history]
    }), 200
