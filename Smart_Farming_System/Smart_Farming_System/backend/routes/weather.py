from flask import Blueprint, jsonify, request
from backend.services.weather_service import WeatherService
from backend.middleware.auth_middleware import token_required

weather_bp = Blueprint('weather_api', __name__, url_prefix='/api/weather')

@weather_bp.route('/latest', methods=['GET'])
@token_required
def get_latest():
    """Retrieves the latest local weather forecast logs."""
    weather = WeatherService.get_latest_weather()
    if not weather:
        # Return fallback template defaults if none logged yet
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

@weather_bp.route('/history', methods=['GET'])
@token_required
def get_history():
    """Retrieves historical lists of weather updates."""
    limit = request.args.get('limit', 10, type=int)
    history = WeatherService.get_history(limit)
    return jsonify({
        "status": "success",
        "count": len(history),
        "data": [w.to_dict() for w in history]
    }), 200

@weather_bp.route('/log', methods=['POST'])
@token_required
def log_weather():
    """Manually registers a new weather report (e.g. from background weather services)."""
    data = request.get_json(silent=True) or {}
    try:
        temp = float(data.get('temp', 0.0))
        hum = float(data.get('humidity', 0.0))
        cond = data.get('condition_desc', 'Unknown')
        rain = float(data.get('rain_probability', 0.0))
        press = float(data.get('pressure', 1013.0))
    except (TypeError, ValueError):
        return jsonify({
            "status": "error",
            "message": "Invalid numeric parameter values."
        }), 400

    try:
        weather = WeatherService.log_weather(temp, hum, cond, rain, press)
        return jsonify({
            "status": "success",
            "data": weather.to_dict()
        }), 201
    except ValueError as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Server failure: {e}"
        }), 500
