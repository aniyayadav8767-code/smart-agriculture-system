from flask import Blueprint, jsonify, request
from backend.app import db
from backend.prediction import run_soil_moisture_prediction, calculate_disease_outbreak_risk

prediction_api_bp = Blueprint('prediction_api', __name__)

@prediction_api_bp.route('/prediction/run', methods=['POST'])
def post_run_prediction():
    """Runs high-accuracy forecasting predictors and logs results."""
    node_id = request.form.get('node_id', 'esp8266_node_01')
    
    try:
        moisture_prediction = run_soil_moisture_prediction(node_id)
        disease_risk = calculate_disease_outbreak_risk(node_id)
        
        return jsonify({
            "status": "success",
            "predictions": {
                "soil_moisture_forecast": moisture_prediction,
                "disease_outbreak_risk": disease_risk
            }
        }), 200
    except Exception as e:
        db.insert_system_log("PREDICTION_API", "ERROR", f"Prediction execution failed: {e}")
        return jsonify({
            "status": "error",
            "message": f"Analytics engine failed: {e}"
        }), 500

@prediction_api_bp.route('/prediction/history', methods=['GET'])
def get_prediction_history():
    """Retrieves list of output logs from previous predictive calculations."""
    limit = request.args.get('limit', 20, type=int)
    predictions = db.fetch_all("SELECT * FROM Predictions ORDER BY predicted_at DESC LIMIT %s", (limit,))
    return jsonify({
        "status": "success",
        "count": len(predictions),
        "data": predictions
    }), 200
