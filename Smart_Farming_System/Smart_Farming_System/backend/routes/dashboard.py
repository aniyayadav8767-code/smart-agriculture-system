from flask import Blueprint, jsonify, request
from backend.services.dashboard_service import DashboardService
from backend.middleware.auth_middleware import token_required

dashboard_bp = Blueprint('dashboard_api', __name__, url_prefix='/api/dashboard')

@dashboard_bp.route('/summary', methods=['GET'])
@token_required
def get_summary():
    """Retrieves aggregated stats for the main user dashboard."""
    node_id = request.args.get('node_id')
    try:
        summary = DashboardService.get_summary(node_id)
        return jsonify({
            "status": "success",
            "data": summary
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Failed fetching dashboard overview: {e}"
        }), 500
