from flask import Blueprint, jsonify, request
from backend.services.prediction_service import PredictionService
from backend.middleware.auth_middleware import login_required

prediction_routes_bp = Blueprint('prediction_routes_api', __name__, url_prefix='/api/predictions')

@prediction_routes_bp.route('', methods=['GET'])
@login_required
def get_latest_prediction():
    """Retrieves the single latest predictive analytics logs."""
    pred_type = request.args.get('type')
    prediction = PredictionService.get_latest_prediction(pred_type)
    if not prediction:
        return jsonify({
            "status": "error",
            "message": "No predictions found."
        }), 404
        
    return jsonify({
        "status": "success",
        "data": prediction.to_dict()
    }), 200

@prediction_routes_bp.route('/history', methods=['GET'])
@login_required
def get_prediction_history():
    """Retrieves previous prediction run datasets."""
    limit = request.args.get('limit', 10, type=int)
    history = PredictionService.get_prediction_history(limit)
    return jsonify({
        "status": "success",
        "count": len(history),
        "data": [p.to_dict() for p in history]
    }), 200
