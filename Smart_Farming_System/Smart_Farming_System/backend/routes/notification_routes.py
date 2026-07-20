from flask import Blueprint, jsonify, request
from backend.services.notification_service import NotificationService
from backend.middleware.auth_middleware import login_required

notification_routes_bp = Blueprint('notification_routes_api', __name__, url_prefix='/api/notifications')

@notification_routes_bp.route('', methods=['GET'])
@login_required
def get_notifications():
    """Retrieves system notifications with optional unread filter."""
    unread_only = request.args.get('unread', 'false').lower() == 'true'
    limit = request.args.get('limit', 20, type=int)

    notifications = NotificationService.get_notifications(unread_only, limit)
    return jsonify({
        "status": "success",
        "count": len(notifications),
        "data": [n.to_dict() for n in notifications]
    }), 200

@notification_routes_bp.route('/<int:notification_id>/read', methods=['PUT'])
@login_required
def mark_as_read(notification_id):
    """Flags a specific notification as read."""
    success = NotificationService.mark_notification_as_read(notification_id)
    if not success:
        return jsonify({
            "status": "error",
            "message": f"Notification with ID {notification_id} not found."
        }), 404
        
    return jsonify({
        "status": "success",
        "message": "Notification flagged as read successfully."
    }), 200
