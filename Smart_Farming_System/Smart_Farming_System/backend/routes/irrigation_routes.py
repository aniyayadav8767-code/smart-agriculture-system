from flask import Blueprint, jsonify, request
from backend.services.irrigation_service import IrrigationService
from backend.middleware.auth_middleware import login_required
from backend.services.notification_service import NotificationService

irrigation_routes_bp = Blueprint('irrigation_routes_api', __name__, url_prefix='/api/pump')

@irrigation_routes_bp.route('/status', methods=['GET'])
@login_required
def get_pump_status():
    """Retrieves the current operational status of the water pump."""
    node_id = request.args.get('node_id', 'esp8266_chilli_01')
    status = IrrigationService.get_pump_status(node_id)
    return jsonify({
        "status": "success",
        "pump_state": status
    }), 200

@irrigation_routes_bp.route('/start', methods=['POST'])
@login_required
def post_pump_start():
    """Triggers manual water pump start."""
    data = request.get_json(silent=True) or {}
    node_id = data.get('node_id', 'esp8266_chilli_01')
    
    try:
        log = IrrigationService.update_pump_status(node_id, 'START', 'MANUAL')
        NotificationService.create_notification(
            "Pump Manual Activation",
            "Irrigation pump started manually via dashboard override.",
            "INFO"
        )
        return jsonify({
            "status": "success",
            "pump_state": "START",
            "message": "Start command dispatched.",
            "data": log.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Start command failed: {e}"
        }), 500

@irrigation_routes_bp.route('/stop', methods=['POST'])
@login_required
def post_pump_stop():
    """Triggers manual water pump stop."""
    data = request.get_json(silent=True) or {}
    node_id = data.get('node_id', 'esp8266_chilli_01')
    
    try:
        log = IrrigationService.update_pump_status(node_id, 'STOP', 'MANUAL')
        NotificationService.create_notification(
            "Pump Manual Shutdown",
            f"Irrigation pump shut down manually. Active duration: {log.duration_seconds} seconds.",
            "INFO"
        )
        return jsonify({
            "status": "success",
            "pump_state": "STOP",
            "message": "Stop command dispatched.",
            "data": log.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Stop command failed: {e}"
        }), 500
