from flask import Blueprint, jsonify, request
from backend.services.dashboard_service import DashboardService
from backend.middleware.auth_middleware import login_required

dashboard_routes_bp = Blueprint('dashboard_routes_api', __name__, url_prefix='/api/dashboard')

@dashboard_routes_bp.route('', methods=['GET'])
@login_required
def get_dashboard():
    """Retrieves aggregated summary statistics for the dashboard view."""
    node_id = request.args.get('node_id')
    try:
        summary = DashboardService.get_dashboard_summary(node_id)
        return jsonify({
            "status": "success",
            "data": summary
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Failed fetching dashboard overview: {e}"
        }), 500
