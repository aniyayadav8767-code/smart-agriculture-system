from flask import Blueprint, jsonify, request
from backend.app import db
from backend.irrigation import change_pump_state
import datetime

irrigation_api_bp = Blueprint('irrigation_api', __name__)

@irrigation_api_bp.route('/pump/status', methods=['GET'])
def get_pump_status():
    """Retrieve the latest operational state of the irrigation valve pump."""
    status_log = db.fetch_one("SELECT action, logged_at FROM Pump_Logs ORDER BY logged_at DESC LIMIT 1")
    state = "STOP"
    time_logged = None
    if status_log:
        state = status_log['action']
        time_logged = status_log['logged_at']
        
    return jsonify({
        "status": "success",
        "pump_state": state,
        "last_updated": time_logged
    }), 200

@irrigation_api_bp.route('/pump/start', methods=['POST'])
def post_pump_start():
    """Triggers irrigation start signal (Manual Override)."""
    node_id = request.form.get('node_id', 'esp8266_node_01')
    success = change_pump_state(node_id, "START", "MANUAL")
    if success:
        db.insert_notification("Pump Manual Activation", "Irrigation pump started manually via dashboard override.", "INFO")
        return jsonify({
            "status": "success",
            "pump_state": "START",
            "message": "Start relay signal dispatched."
        }), 200
    return jsonify({
        "status": "error",
        "message": "Failed logging pump event."
    }), 500

@irrigation_api_bp.route('/pump/stop', methods=['POST'])
def post_pump_stop():
    """Triggers irrigation stop signal (Manual Override)."""
    node_id = request.form.get('node_id', 'esp8266_node_01')
    
    # Calculate operating duration
    last_start = db.fetch_one("SELECT logged_at FROM Pump_Logs WHERE node_id = %s AND action = 'START' ORDER BY logged_at DESC LIMIT 1", (node_id,))
    duration = 0
    if last_start:
        try:
            # Parse database timestamp string
            dt_start = datetime.datetime.strptime(str(last_start['logged_at']), '%Y-%m-%d %H:%M:%S')
            duration = int((datetime.datetime.now() - dt_start).total_seconds())
        except Exception:
            duration = 120 # Mock 2 mins default fallback
            
    success = change_pump_state(node_id, "STOP", "MANUAL", duration)
    if success:
        db.insert_notification("Pump Manual Shutdown", f"Irrigation pump shut down manually. Active duration: {duration} seconds.", "INFO")
        return jsonify({
            "status": "success",
            "pump_state": "STOP",
            "message": "Stop relay signal dispatched."
        }), 200
    return jsonify({
        "status": "error",
        "message": "Failed logging pump event."
    }), 500
