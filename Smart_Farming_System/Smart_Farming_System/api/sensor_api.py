from flask import Blueprint, jsonify, request
from backend.app import db
from backend.sensor_handler import process_sensor_payload

sensor_api_bp = Blueprint('sensor_api', __name__)

@sensor_api_bp.route('/sensor/latest', methods=['GET'])
def get_latest_sensors():
    """Returns the most recent single sensor telemetry dataset."""
    reading = db.fetch_one("SELECT * FROM Sensor_Data ORDER BY recorded_at DESC LIMIT 1")
    if reading:
        return jsonify({
            "status": "success",
            "data": reading
        }), 200
    return jsonify({
        "status": "error",
        "message": "No reading logs found in database."
    }), 404

@sensor_api_bp.route('/sensor/history', methods=['GET'])
def get_sensor_history():
    """Returns historical sensor telemetry records list."""
    limit = request.args.get('limit', 20, type=int)
    readings = db.fetch_all("SELECT * FROM Sensor_Data ORDER BY recorded_at DESC LIMIT %s", (limit,))
    return jsonify({
        "status": "success",
        "count": len(readings),
        "data": readings
    }), 200

@sensor_api_bp.route('/sensor/update', methods=['POST'])
def post_sensor_update():
    """Ingests sensor updates sent from hardware nodes (ESP8266)."""
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({
            "status": "error",
            "message": "Request body must be a valid JSON."
        }), 400
        
    success, msg = process_sensor_payload(payload)
    if success:
        return jsonify({
            "status": "success",
            "message": msg
        }), 200
        
    return jsonify({
        "status": "error",
        "message": msg
    }), 422
