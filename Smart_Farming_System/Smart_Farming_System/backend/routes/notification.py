from flask import Blueprint, jsonify, request
from backend.services.notification_service import NotificationService
from backend.middleware.auth_middleware import token_required

notification_bp = Blueprint('notification_api', __name__, url_prefix='/api/notifications')

@notification_bp.route('', methods=['GET'])
@token_required
def get_notifications():
    """Retrieves notifications with optional unread filter."""
    unread_only = request.args.get('unread', 'false').lower() == 'true'
    limit = request.args.get('limit', 20, type=int)

    if unread_only:
        notifications = NotificationService.get_unread(limit)
    else:
        notifications = NotificationService.get_all(limit)

    return jsonify({
        "status": "success",
        "count": len(notifications),
        "data": [n.to_dict() for n in notifications]
    }), 200

@notification_bp.route('/<int:notification_id>/read', methods=['POST'])
@token_required
def mark_read(notification_id):
    """Flags a specific notification as read."""
    success = NotificationService.mark_as_read(notification_id)
    if not success:
        return jsonify({
            "status": "error",
            "message": f"Notification with ID {notification_id} not found."
        }), 404
        
    return jsonify({
        "status": "success",
        "message": "Notification flagged as read."
    }), 200

@notification_bp.route('/<int:notification_id>', methods=['DELETE'])
@token_required
def delete_notification(notification_id):
    """Deletes a notification from log repository."""
    success = NotificationService.delete_notification(notification_id)
    if not success:
        return jsonify({
            "status": "error",
            "message": f"Notification with ID {notification_id} not found."
        }), 404
        
    return jsonify({
        "status": "success",
        "message": "Notification deleted successfully."
    }), 200
