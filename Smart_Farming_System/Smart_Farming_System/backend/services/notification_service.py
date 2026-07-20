from datetime import datetime
from backend.extensions import db
from backend.models.notification import Notification
from backend.services.system_log_service import SystemLogService

class NotificationService:
    @staticmethod
    def get_notifications(unread_only: bool = False, limit: int = 20):
        """Retrieves system notifications with optional unread filter."""
        query = Notification.query
        if unread_only:
            query = query.filter_by(is_read=0)
        return query.order_by(Notification.created_at.desc()).limit(limit).all()

    @staticmethod
    def mark_notification_as_read(notification_id: int) -> bool:
        """Flags a specific notification as read."""
        notif = Notification.query.get(notification_id)
        if not notif:
            return False

        notif.is_read = 1
        try:
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            SystemLogService.log("NOTIFICATION_SERVICE", "ERROR", f"Failed marking notification {notification_id} as read: {e}")
            return False

    @staticmethod
    def create_notification(title: str, message: str, type: str = 'INFO') -> Notification:
        """Stores a new notification event warning."""
        if type not in ['ALERT', 'WARNING', 'INFO']:
            raise ValueError("Notification type must be 'ALERT', 'WARNING', or 'INFO'.")

        notif = Notification(title=title, message=message, type=type, is_read=0)
        try:
            db.session.add(notif)
            db.session.commit()
            return notif
        except Exception as e:
            db.session.rollback()
            SystemLogService.log("NOTIFICATION_SERVICE", "ERROR", f"Failed saving notification: {e}")
            return None

    @staticmethod
    def delete_notification(notification_id: int) -> bool:
        """Deletes a notification from log repository."""
        notif = Notification.query.get(notification_id)
        if not notif:
            return False
            
        try:
            db.session.delete(notif)
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            SystemLogService.log("NOTIFICATION_SERVICE", "ERROR", f"Failed deleting notification {notification_id}: {e}")
            return False
