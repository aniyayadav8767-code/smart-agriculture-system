from flask import Blueprint, jsonify, request
from backend.services.irrigation_service import IrrigationService
from backend.middleware.auth_middleware import token_required

irrigation_bp = Blueprint('irrigation_api', __name__, url_prefix='/api/irrigation')

@irrigation_bp.route('/status', methods=['GET'])
@token_required
def get_status():
    """Retrieves the current state of the irrigation valve pump."""
    node_id = request.args.get('node_id')
    state = IrrigationService.get_latest_status(node_id)
    return jsonify({
        "status": "success",
        "pump_state": state
    }), 200

@irrigation_bp.route('/toggle', methods=['POST'])
@token_required
def toggle_pump():
    """Triggers manual water pump START or STOP activation."""
    data = request.get_json(silent=True) or {}
    node_id = data.get('node_id', 'esp8266_chilli_01')
    action = data.get('action') # START or STOP

    if action not in ['START', 'STOP']:
        return jsonify({
            "status": "error",
            "message": "Action must be either 'START' or 'STOP'."
        }), 400

    try:
        duration = 0
        if action == 'STOP':
            duration = IrrigationService._calculate_running_duration(node_id)
            
        log = IrrigationService.log_pump_action(node_id, action, "MANUAL", duration)
        return jsonify({
            "status": "success",
            "message": f"Pump command '{action}' logged successfully.",
            "data": log.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Irrigation command execution failed: {e}"
        }), 500

@irrigation_bp.route('/logs', methods=['GET'])
@token_required
def get_logs():
    """Retrieves historical pump command entries."""
    node_id = request.args.get('node_id')
    limit = request.args.get('limit', 20, type=int)
    logs = IrrigationService.get_logs(node_id, limit)
    return jsonify({
        "status": "success",
        "count": len(logs),
        "data": [l.to_dict() for l in logs]
    }), 200

@irrigation_bp.route('/evaluate', methods=['POST'])
@token_required
def evaluate_rules():
    """Evaluates rules for automated pump activation based on latest telemetry."""
    data = request.get_json(silent=True) or {}
    node_id = data.get('node_id')
    if not node_id:
        return jsonify({
            "status": "error",
            "message": "Missing required field: node_id."
        }), 400

    try:
        decision = IrrigationService.evaluate_rules(node_id)
        return jsonify({
            "status": "success",
            "decision": decision
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Rules evaluation failed: {e}"
        }), 500
