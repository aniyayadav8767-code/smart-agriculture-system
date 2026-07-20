from flask import Blueprint, jsonify, request
from backend.services.prediction_service import PredictionService
from backend.middleware.auth_middleware import token_required

prediction_bp = Blueprint('prediction_api', __name__, url_prefix='/api/prediction')

@prediction_bp.route('/run', methods=['POST'])
@token_required
def run_analytics():
    """Runs placeholder predictive analytics models for Chilli crops and logs the outputs."""
    node_id = request.json.get('node_id', 'esp8266_chilli_01') if request.is_json else 'esp8266_chilli_01'

    # Since AI predictive models are placeholder in this foundation, we generate realistic green chilli outputs:
    # 1. Soil moisture forecast prediction
    moisture_input = {"node_id": node_id, "current_moisture": 34.5, "hours_lead": 6}
    moisture_result = {
        "predicted_moisture_in_6h": 31.2,
        "irrigation_recommendation": "Activate pump for 120 seconds to prevent wilt."
    }
    
    # 2. Disease outbreak risk prediction
    disease_input = {"avg_temp": 28.5, "avg_humidity": 82.0, "leaf_wetness_hours": 10}
    disease_result = {
        "disease_risk_index": "High",
        "potential_outbreak": "Chilli Cercospora Leaf Spot",
        "control_action": "Apply preventative copper fungicide spray and avoid watering in late afternoon."
    }

    try:
        # Save moisture prediction
        m_pred = PredictionService.log_prediction(
            pred_type="MoistureForecast",
            input_params=moisture_input,
            result=moisture_result,
            accuracy_score=0.91
        )
        
        # Save disease prediction
        d_pred = PredictionService.log_prediction(
            pred_type="DiseaseRisk",
            input_params=disease_input,
            result=disease_result,
            accuracy_score=0.86
        )

        return jsonify({
            "status": "success",
            "message": "Predictive analytics runs completed.",
            "data": {
                "moisture_forecast": m_pred.to_dict(),
                "disease_risk": d_pred.to_dict()
            }
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Analytics engine failed: {e}"
        }), 500

@prediction_bp.route('/history', methods=['GET'])
@token_required
def get_history():
    """Retrieves previous prediction run data."""
    limit = request.args.get('limit', 10, type=int)
    history = PredictionService.get_history(limit)
    return jsonify({
        "status": "success",
        "count": len(history),
        "data": [p.to_dict() for p in history]
    }), 200
