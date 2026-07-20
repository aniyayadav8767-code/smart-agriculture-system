from flask import Blueprint, jsonify, request
from backend.services.sensor_service import SensorService
from backend.middleware.auth_middleware import token_required

sensor_bp = Blueprint('sensor_api', __name__, url_prefix='/api/sensors')

@sensor_bp.route('/latest', methods=['GET'])
@token_required
def get_latest():
    """Retrieves the single latest telemetry report."""
    node_id = request.args.get('node_id')
    reading = SensorService.get_latest_reading(node_id)
    if not reading:
        return jsonify({
            "status": "error",
            "message": "No telemetry readings logged in system."
        }), 404
        
    return jsonify({
        "status": "success",
        "data": reading.to_dict()
    }), 200

@sensor_bp.route('/history', methods=['GET'])
@token_required
def get_history():
    """Retrieves list of historical telemetries."""
    node_id = request.args.get('node_id')
    limit = request.args.get('limit', 20, type=int)
    
    readings = SensorService.get_history(node_id, limit)
    return jsonify({
        "status": "success",
        "count": len(readings),
        "data": [r.to_dict() for r in readings]
    }), 200

@sensor_bp.route('/ingest', methods=['POST'])
def ingest():
    """Ingests real-time sensor packets. (Typically requested by nodes without auth token)."""
    data = request.get_json(silent=True) or {}
    node_id = data.get('node_id')
    
    # Extract values
    try:
        temp = float(data.get('temperature', 0.0))
        hum = float(data.get('humidity', 0.0))
        moisture = float(data.get('soil_moisture', 0.0))
        s_temp = float(data.get('soil_temperature', 0.0))
        light = float(data.get('light_intensity', 0.0))
        water_level = float(data.get('water_level', 100.0))
    except (TypeError, ValueError):
        return jsonify({
            "status": "error",
            "message": "Invalid numeric parameter values."
        }), 400

    if not node_id:
        return jsonify({
            "status": "error",
            "message": "Missing required field: node_id."
        }), 400

    try:
        reading = SensorService.ingest_reading(node_id, temp, hum, moisture, s_temp, light, water_level)
        return jsonify({
            "status": "success",
            "message": "Telemetry logged successfully.",
            "data": reading.to_dict()
        }), 201
    except ValueError as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Ingestion pipeline failure: {e}"
        }), 500
